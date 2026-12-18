# Complete assembly capture

Windows Client 26.70.i64; AMD64; session ab1c78d6. Actual array lengths, advancing cursors and final done checked.

```json
{
  "addr": "0x142B6C910",
  "pages": [
    {
      "addr": "0x142B6C910",
      "asm": {
        "name": "sub_142B6C910",
        "start_ea": "0x142b6c910",
        "segment": ".text",
        "lines": [
          {
            "addr": "142b6c910",
            "instruction": "push rbp",
            "label": "sub_142B6C910"
          },
          {
            "addr": "142b6c911",
            "instruction": "push r15"
          },
          {
            "addr": "142b6c913",
            "instruction": "push r14"
          },
          {
            "addr": "142b6c915",
            "instruction": "push r13"
          },
          {
            "addr": "142b6c917",
            "instruction": "push r12"
          },
          {
            "addr": "142b6c919",
            "instruction": "push rsi"
          },
          {
            "addr": "142b6c91a",
            "instruction": "push rdi"
          },
          {
            "addr": "142b6c91b",
            "instruction": "push rbx"
          },
          {
            "addr": "142b6c91c",
            "instruction": "sub rsp, 558h"
          },
          {
            "addr": "142b6c923",
            "instruction": "lea rbp, [rsp+80h]"
          },
          {
            "addr": "142b6c92b",
            "instruction": "movaps [rbp+510h+var_50], xmm6"
          },
          {
            "addr": "142b6c932",
            "instruction": "mov [rbp+510h+var_60], 0FFFFFFFFFFFFFFFEh"
          },
          {
            "addr": "142b6c93d",
            "instruction": "mov r14, rdx"
          },
          {
            "addr": "142b6c940",
            "instruction": "mov rdi, rcx"
          },
          {
            "addr": "142b6c943",
            "instruction": "mov r15, [rcx]"
          },
          {
            "addr": "142b6c946",
            "instruction": "lea rsi, [r15+70h]"
          },
          {
            "addr": "142b6c94a",
            "instruction": "mov rcx, rsi; _Mtx_t",
            "comments": [
              "_Mtx_t"
            ]
          },
          {
            "addr": "142b6c94d",
            "instruction": "call _Mtx_lock",
            "refs": [
              {
                "addr": "0x1500caa80",
                "name": "_Mtx_lock"
              }
            ]
          },
          {
            "addr": "142b6c952",
            "instruction": "test eax, eax"
          },
          {
            "addr": "142b6c954",
            "instruction": "mov [rbp+510h+var_168], r14"
          },
          {
            "addr": "142b6c95b",
            "instruction": "jnz loc_142B6F25F",
            "refs": [
              {
                "addr": "0x142b6f25f",
                "name": "loc_142B6F25F"
              }
            ]
          },
          {
            "addr": "142b6c961",
            "instruction": "cmp dword ptr [r15+0BCh], 7FFFFFFFh"
          },
          {
            "addr": "142b6c96c",
            "instruction": "jz loc_142B6F26A",
            "refs": [
              {
                "addr": "0x142b6f26a",
                "name": "loc_142B6F26A"
              }
            ]
          },
          {
            "addr": "142b6c972",
            "instruction": "mov [rbp+510h+var_2F8], rsi"
          },
          {
            "addr": "142b6c979",
            "instruction": "mov [rbp+510h+var_338], 0"
          },
          {
            "addr": "142b6c980",
            "instruction": "xorps xmm6, xmm6"
          },
          {
            "addr": "142b6c983",
            "instruction": "movups [rbp+510h+var_330], xmm6"
          },
          {
            "addr": "142b6c98a",
            "instruction": "cmp byte ptr [rdi+8], 0"
          },
          {
            "addr": "142b6c98e",
            "instruction": "jz short loc_142B6C9A6",
            "refs": [
              {
                "addr": "0x142b6c9a6",
                "name": "loc_142B6C9A6"
              }
            ]
          },
          {
            "addr": "142b6c990",
            "instruction": "mov rax, 7FFFFFFFFFFFFFFFh"
          },
          {
            "addr": "142b6c99a",
            "instruction": "mov [rbp+510h+var_298], rax"
          },
          {
            "addr": "142b6c9a1",
            "instruction": "jmp loc_142B6CAB1",
            "refs": [
              {
                "addr": "0x142b6cab1",
                "name": "loc_142B6CAB1"
              }
            ]
          },
          {
            "addr": "142b6c9a6",
            "instruction": "call _Query_perf_frequency",
            "label": "loc_142B6C9A6",
            "refs": [
              {
                "addr": "0x1500ca9b0",
                "name": "_Query_perf_frequency"
              }
            ]
          },
          {
            "addr": "142b6c9ab",
            "instruction": "mov rbx, rax"
          },
          {
            "addr": "142b6c9ae",
            "instruction": "call _Query_perf_counter",
            "refs": [
              {
                "addr": "0x1500ca9c0",
                "name": "_Query_perf_counter"
              }
            ]
          },
          {
            "addr": "142b6c9b3",
            "instruction": "cmp rbx, 16E3600h"
          },
          {
            "addr": "142b6c9ba",
            "instruction": "jz short loc_142B6C9CE",
            "refs": [
              {
                "addr": "0x142b6c9ce",
                "name": "loc_142B6C9CE"
              }
            ]
          },
          {
            "addr": "142b6c9bc",
            "instruction": "cmp rbx, 989680h"
          },
          {
            "addr": "142b6c9c3",
            "instruction": "jnz short loc_142B6CA26",
            "refs": [
              {
                "addr": "0x142b6ca26",
                "name": "loc_142B6CA26"
              }
            ]
          },
          {
            "addr": "142b6c9c5",
            "instruction": "imul rdx, rax, 64h ; 'd'"
          },
          {
            "addr": "142b6c9c9",
            "instruction": "jmp loc_142B6CA6A",
            "refs": [
              {
                "addr": "0x142b6ca6a",
                "name": "loc_142B6CA6A"
              }
            ]
          },
          {
            "addr": "142b6c9ce",
            "instruction": "mov rcx, rax",
            "label": "loc_142B6C9CE"
          },
          {
            "addr": "142b6c9d1",
            "instruction": "mov r9, 0B2F4FC0794908CF3h"
          },
          {
            "addr": "142b6c9db",
            "instruction": "imul r9"
          },
          {
            "addr": "142b6c9de",
            "instruction": "mov r8, rdx"
          },
          {
            "addr": "142b6c9e1",
            "instruction": "add r8, rcx"
          },
          {
            "addr": "142b6c9e4",
            "instruction": "mov rax, r8"
          },
          {
            "addr": "142b6c9e7",
            "instruction": "shr rax, 3Fh"
          },
          {
            "addr": "142b6c9eb",
            "instruction": "sar r8, 18h"
          },
          {
            "addr": "142b6c9ef",
            "instruction": "add r8, rax"
          },
          {
            "addr": "142b6c9f2",
            "instruction": "imul rax, r8, 16E3600h"
          },
          {
            "addr": "142b6c9f9",
            "instruction": "sub rcx, rax"
          },
          {
            "addr": "142b6c9fc",
            "instruction": "imul rcx, 3B9ACA00h"
          },
          {
            "addr": "142b6ca03",
            "instruction": "mov rax, rcx"
          },
          {
            "addr": "142b6ca06",
            "instruction": "imul r9"
          },
          {
            "addr": "142b6ca09",
            "instruction": "imul rax, r8, 3B9ACA00h"
          },
          {
            "addr": "142b6ca10",
            "instruction": "add rdx, rcx"
          },
          {
            "addr": "142b6ca13",
            "instruction": "mov rcx, rdx"
          },
          {
            "addr": "142b6ca16",
            "instruction": "shr rcx, 3Fh"
          },
          {
            "addr": "142b6ca1a",
            "instruction": "sar rdx, 18h"
          },
          {
            "addr": "142b6ca1e",
            "instruction": "add rdx, rcx"
          },
          {
            "addr": "142b6ca21",
            "instruction": "add rdx, rax"
          },
          {
            "addr": "142b6ca24",
            "instruction": "jmp short loc_142B6CA6A",
            "refs": [
              {
                "addr": "0x142b6ca6a",
                "name": "loc_142B6CA6A"
              }
            ]
          },
          {
            "addr": "142b6ca26",
            "instruction": "mov rcx, rax",
            "label": "loc_142B6CA26"
          },
          {
            "addr": "142b6ca29",
            "instruction": "or rcx, rbx"
          },
          {
            "addr": "142b6ca2c",
            "instruction": "shr rcx, 20h"
          },
          {
            "addr": "142b6ca30",
            "instruction": "jz short loc_142B6CA39",
            "refs": [
              {
                "addr": "0x142b6ca39",
                "name": "loc_142B6CA39"
              }
            ]
          },
          {
            "addr": "142b6ca32",
            "instruction": "cqo"
          },
          {
            "addr": "142b6ca34",
            "instruction": "idiv rbx"
          },
          {
            "addr": "142b6ca37",
            "instruction": "jmp short loc_142B6CA3D",
            "refs": [
              {
                "addr": "0x142b6ca3d",
                "name": "loc_142B6CA3D"
              }
            ]
          },
          {
            "addr": "142b6ca39",
            "instruction": "xor edx, edx",
            "label": "loc_142B6CA39"
          },
          {
            "addr": "142b6ca3b",
            "instruction": "div ebx"
          },
          {
            "addr": "142b6ca3d",
            "instruction": "imul rcx, rax, 3B9ACA00h",
            "label": "loc_142B6CA3D"
          },
          {
            "addr": "142b6ca44",
            "instruction": "imul rax, rdx, 3B9ACA00h"
          },
          {
            "addr": "142b6ca4b",
            "instruction": "mov rdx, rax"
          },
          {
            "addr": "142b6ca4e",
            "instruction": "or rdx, rbx"
          },
          {
            "addr": "142b6ca51",
            "instruction": "shr rdx, 20h"
          },
          {
            "addr": "142b6ca55",
            "instruction": "jz short loc_142B6CA61",
            "refs": [
              {
                "addr": "0x142b6ca61",
                "name": "loc_142B6CA61"
              }
            ]
          },
          {
            "addr": "142b6ca57",
            "instruction": "cqo"
          },
          {
            "addr": "142b6ca59",
            "instruction": "idiv rbx"
          },
          {
            "addr": "142b6ca5c",
            "instruction": "mov rdx, rax"
          },
          {
            "addr": "142b6ca5f",
            "instruction": "jmp short loc_142B6CA67",
            "refs": [
              {
                "addr": "0x142b6ca67",
                "name": "loc_142B6CA67"
              }
            ]
          },
          {
            "addr": "142b6ca61",
            "instruction": "xor edx, edx",
            "label": "loc_142B6CA61"
          },
          {
            "addr": "142b6ca63",
            "instruction": "div ebx"
          },
          {
            "addr": "142b6ca65",
            "instruction": "mov edx, eax"
          },
          {
            "addr": "142b6ca67",
            "instruction": "add rdx, rcx",
            "label": "loc_142B6CA67"
          },
          {
            "addr": "142b6ca6a",
            "instruction": "add rdx, 0F4240h",
            "label": "loc_142B6CA6A"
          },
          {
            "addr": "142b6ca71",
            "instruction": "mov rax, [rdi+18h]"
          },
          {
            "addr": "142b6ca75",
            "instruction": "test rax, rax"
          },
          {
            "addr": "142b6ca78",
            "instruction": "mov [rbp+510h+var_298], rdx"
          },
          {
            "addr": "142b6ca7f",
            "instruction": "jz short loc_142B6CAB1",
            "refs": [
              {
                "addr": "0x142b6cab1",
                "name": "loc_142B6CAB1"
              }
            ]
          },
          {
            "addr": "142b6ca81",
            "instruction": "cmp dword ptr [rax+8], 0"
          },
          {
            "addr": "142b6ca85",
            "instruction": "jz short loc_142B6CAB1",
            "refs": [
              {
                "addr": "0x142b6cab1",
                "name": "loc_142B6CAB1"
              }
            ]
          },
          {
            "addr": "142b6ca87",
            "instruction": "mov rcx, [rdi+10h]"
          },
          {
            "addr": "142b6ca8b",
            "instruction": "mov [rbp+510h+var_420], rcx"
          },
          {
            "addr": "142b6ca92",
            "instruction": "mov [rbp+510h+var_418], rax"
          },
          {
            "addr": "142b6ca99",
            "instruction": "lock inc dword ptr [rax+0Ch]"
          },
          {
            "addr": "142b6ca9d",
            "instruction": "lea rcx, [rbp+510h+var_338]",
            "label": "loc_142B6CA9D"
          },
          {
            "addr": "142b6caa4",
            "instruction": "lea rdx, [rbp+510h+var_420]"
          },
          {
            "addr": "142b6caab",
            "instruction": "call sub_1431B5630",
            "refs": [
              {
                "addr": "0x1431b5630",
                "name": "sub_1431B5630"
              }
            ]
          },
          {
            "addr": "142b6cab0",
            "instruction": "nop"
          },
          {
            "addr": "142b6cab1",
            "instruction": "movaps xmmword ptr [rbp+510h+var_290], xmm6",
            "label": "loc_142B6CAB1"
          },
          {
            "addr": "142b6cab8",
            "instruction": "mov [rbp+510h+var_280], 0"
          },
          {
            "addr": "142b6cac3",
            "instruction": "mov rax, [r15+0C8h]"
          },
          {
            "addr": "142b6caca",
            "instruction": "sub rax, [r15+0C0h]"
          },
          {
            "addr": "142b6cad1",
            "instruction": "sar rax, 3"
          },
          {
            "addr": "142b6cad5",
            "instruction": "mov [rbp+510h+var_310], rax"
          },
          {
            "addr": "142b6cadc",
            "instruction": "lea rbx, [r15+150h]"
          },
          {
            "addr": "142b6cae3",
            "instruction": "lea r14, [rbp+510h+var_200+8]"
          },
          {
            "addr": "142b6caea",
            "instruction": "lea r13, [rbp+510h+var_128]"
          },
          {
            "addr": "142b6caf1",
            "instruction": "xor eax, eax"
          },
          {
            "addr": "142b6caf3",
            "instruction": "mov [rbp+510h+var_108], r15"
          },
          {
            "addr": "142b6cafa",
            "instruction": "mov [rbp+510h+var_90], rbx"
          },
          {
            "addr": "142b6cb01",
            "instruction": "jmp short loc_142B6CB51",
            "refs": [
              {
                "addr": "0x142b6cb51",
                "name": "loc_142B6CB51"
              }
            ]
          },
          {
            "addr": "142b6cb10",
            "instruction": "mov rdi, [rbp+510h+var_290+8]",
            "label": "loc_142B6CB10"
          },
          {
            "addr": "142b6cb17",
            "instruction": "cmp rdi, [rbp+510h+var_280]"
          },
          {
            "addr": "142b6cb1e",
            "instruction": "jz loc_142B6CC0F",
            "refs": [
              {
                "addr": "0x142b6cc0f",
                "name": "loc_142B6CC0F"
              }
            ]
          },
          {
            "addr": "142b6cb24",
            "instruction": "mov r8d, 0B0h; Size",
            "comments": [
              "Size"
            ]
          },
          {
            "addr": "142b6cb2a",
            "instruction": "mov rcx, rdi; void *",
            "comments": [
              "void *"
            ]
          },
          {
            "addr": "142b6cb2d",
            "instruction": "mov rdx, [rbp+510h+Src]; Src",
            "comments": [
              "Src"
            ]
          },
          {
            "addr": "142b6cb34",
            "instruction": "call memcpy",
            "refs": [
              {
                "addr": "0x1500cbf30",
                "name": "memcpy"
              }
            ]
          },
          {
            "addr": "142b6cb39",
            "instruction": "add rdi, 0B0h"
          },
          {
            "addr": "142b6cb40",
            "instruction": "mov [rbp+510h+var_290+8], rdi"
          },
          {
            "addr": "142b6cb47",
            "instruction": "mov rax, [rbp+510h+var_318]",
            "label": "loc_142B6CB47"
          },
          {
            "addr": "142b6cb4e",
            "instruction": "inc rax"
          },
          {
            "addr": "142b6cb51",
            "instruction": "mov [rbp+510h+var_318], rax",
            "label": "loc_142B6CB51"
          },
          {
            "addr": "142b6cb58",
            "instruction": "cmp rax, [rbp+510h+var_310]"
          },
          {
            "addr": "142b6cb5f",
            "instruction": "jz loc_142B6EF4A",
            "refs": [
              {
                "addr": "0x142b6ef4a",
                "name": "loc_142B6EF4A"
              }
            ]
          },
          {
            "addr": "142b6cb65",
            "instruction": "mov rax, [r15+110h]"
          },
          {
            "addr": "142b6cb6c",
            "instruction": "inc rax"
          },
          {
            "addr": "142b6cb6f",
            "instruction": "mov rcx, [r15+0C0h]"
          },
          {
            "addr": "142b6cb76",
            "instruction": "mov r8, [r15+0C8h]"
          },
          {
            "addr": "142b6cb7d",
            "instruction": "sub r8, rcx"
          },
          {
            "addr": "142b6cb80",
            "instruction": "sar r8, 3"
          },
          {
            "addr": "142b6cb84",
            "instruction": "mov rdx, rax"
          },
          {
            "addr": "142b6cb87",
            "instruction": "or rdx, r8"
          },
          {
            "addr": "142b6cb8a",
            "instruction": "shr rdx, 20h"
          },
          {
            "addr": "142b6cb8e",
            "instruction": "jz short loc_142B6CBA0",
            "refs": [
              {
                "addr": "0x142b6cba0",
                "name": "loc_142B6CBA0"
              }
            ]
          },
          {
            "addr": "142b6cb90",
            "instruction": "xor edx, edx"
          },
          {
            "addr": "142b6cb92",
            "instruction": "div r8"
          },
          {
            "addr": "142b6cb95",
            "instruction": "jmp short loc_142B6CBA5",
            "refs": [
              {
                "addr": "0x142b6cba5",
                "name": "loc_142B6CBA5"
              }
            ]
          },
          {
            "addr": "142b6cba0",
            "instruction": "xor edx, edx",
            "label": "loc_142B6CBA0"
          },
          {
            "addr": "142b6cba2",
            "instruction": "div r8d"
          },
          {
            "addr": "142b6cba5",
            "instruction": "mov [r15+110h], rdx",
            "label": "loc_142B6CBA5"
          },
          {
            "addr": "142b6cbac",
            "instruction": "mov rax, [rcx+rdx*8]"
          },
          {
            "addr": "142b6cbb0",
            "instruction": "mov [rbp+510h+Src], rax"
          },
          {
            "addr": "142b6cbb7",
            "instruction": "cmp byte ptr [rax+198h], 1"
          },
          {
            "addr": "142b6cbbe",
            "instruction": "jz loc_142B6CB10",
            "refs": [
              {
                "addr": "0x142b6cb10",
                "name": "loc_142B6CB10"
              }
            ]
          },
          {
            "addr": "142b6cbc4",
            "instruction": "mov [rbp+510h+var_490], 0Bh"
          },
          {
            "addr": "142b6cbcf",
            "instruction": "lea rax, off_15035BFD0",
            "refs": [
              {
                "addr": "0x15035bfd0",
                "name": "off_15035BFD0"
              }
            ]
          },
          {
            "addr": "142b6cbd6",
            "instruction": "mov [rbp+510h+var_488], rax"
          },
          {
            "addr": "142b6cbdd",
            "instruction": "lea rax, [rbp+510h+var_480]"
          },
          {
            "addr": "142b6cbe4",
            "instruction": "movups xmmword ptr [rax], xmm6"
          },
          {
            "addr": "142b6cbe7",
            "instruction": "call _Query_perf_frequency",
            "refs": [
              {
                "addr": "0x1500ca9b0",
                "name": "_Query_perf_frequency"
              }
            ]
          },
          {
            "addr": "142b6cbec",
            "instruction": "mov rdi, rax"
          },
          {
            "addr": "142b6cbef",
            "instruction": "call _Query_perf_counter",
            "refs": [
              {
                "addr": "0x1500ca9c0",
                "name": "_Query_perf_counter"
              }
            ]
          },
          {
            "addr": "142b6cbf4",
            "instruction": "cmp rdi, 16E3600h"
          },
          {
            "addr": "142b6cbfb",
            "instruction": "jz short loc_142B6CC2B",
            "refs": [
              {
                "addr": "0x142b6cc2b",
                "name": "loc_142B6CC2B"
              }
            ]
          },
          {
            "addr": "142b6cbfd",
            "instruction": "cmp rdi, 989680h"
          },
          {
            "addr": "142b6cc04",
            "instruction": "jnz short loc_142B6CC80",
            "refs": [
              {
                "addr": "0x142b6cc80",
                "name": "loc_142B6CC80"
              }
            ]
          },
          {
            "addr": "142b6cc06",
            "instruction": "imul rdx, rax, 64h ; 'd'"
          },
          {
            "addr": "142b6cc0a",
            "instruction": "jmp loc_142B6CCC4",
            "refs": [
              {
                "addr": "0x142b6ccc4",
                "name": "loc_142B6CCC4"
              }
            ]
          },
          {
            "addr": "142b6cc0f",
            "instruction": "lea rcx, [rbp+510h+var_290]",
            "label": "loc_142B6CC0F"
          },
          {
            "addr": "142b6cc16",
            "instruction": "mov rdx, rdi"
          },
          {
            "addr": "142b6cc19",
            "instruction": "mov r8, [rbp+510h+Src]"
          },
          {
            "addr": "142b6cc20",
            "instruction": "call sub_141E69510",
            "refs": [
              {
                "addr": "0x141e69510",
                "name": "sub_141E69510"
              }
            ]
          },
          {
            "addr": "142b6cc25",
            "instruction": "nop"
          },
          {
            "addr": "142b6cc26",
            "instruction": "jmp loc_142B6CB47",
            "refs": [
              {
                "addr": "0x142b6cb47",
                "name": "loc_142B6CB47"
              }
            ]
          },
          {
            "addr": "142b6cc2b",
            "instruction": "mov rcx, rax",
            "label": "loc_142B6CC2B"
          },
          {
            "addr": "142b6cc2e",
            "instruction": "mov r9, 0B2F4FC0794908CF3h"
          },
          {
            "addr": "142b6cc38",
            "instruction": "imul r9"
          },
          {
            "addr": "142b6cc3b",
            "instruction": "mov r8, rdx"
          },
          {
            "addr": "142b6cc3e",
            "instruction": "add r8, rcx"
          },
          {
            "addr": "142b6cc41",
            "instruction": "mov rax, r8"
          },
          {
            "addr": "142b6cc44",
            "instruction": "shr rax, 3Fh"
          },
          {
            "addr": "142b6cc48",
            "instruction": "sar r8, 18h"
          },
          {
            "addr": "142b6cc4c",
            "instruction": "add r8, rax"
          },
          {
            "addr": "142b6cc4f",
            "instruction": "imul rax, r8, 16E3600h"
          },
          {
            "addr": "142b6cc56",
            "instruction": "sub rcx, rax"
          },
          {
            "addr": "142b6cc59",
            "instruction": "imul rcx, 3B9ACA00h"
          },
          {
            "addr": "142b6cc60",
            "instruction": "mov rax, rcx"
          },
          {
            "addr": "142b6cc63",
            "instruction": "imul r9"
          },
          {
            "addr": "142b6cc66",
            "instruction": "imul rax, r8, 3B9ACA00h"
          },
          {
            "addr": "142b6cc6d",
            "instruction": "add rdx, rcx"
          },
          {
            "addr": "142b6cc70",
            "instruction": "mov rcx, rdx"
          },
          {
            "addr": "142b6cc73",
            "instruction": "shr rcx, 3Fh"
          },
          {
            "addr": "142b6cc77",
            "instruction": "sar rdx, 18h"
          },
          {
            "addr": "142b6cc7b",
            "instruction": "add rdx, rcx"
          },
          {
            "addr": "142b6cc7e",
            "instruction": "jmp short loc_142B6CCC1",
            "refs": [
              {
                "addr": "0x142b6ccc1",
                "name": "loc_142B6CCC1"
              }
            ]
          },
          {
            "addr": "142b6cc80",
            "instruction": "mov rcx, rax",
            "label": "loc_142B6CC80"
          },
          {
            "addr": "142b6cc83",
            "instruction": "or rcx, rdi"
          },
          {
            "addr": "142b6cc86",
            "instruction": "shr rcx, 20h"
          },
          {
            "addr": "142b6cc8a",
            "instruction": "jz short loc_142B6CC96",
            "refs": [
              {
                "addr": "0x142b6cc96",
                "name": "loc_142B6CC96"
              }
            ]
          },
          {
            "addr": "142b6cc8c",
            "instruction": "cqo"
          },
          {
            "addr": "142b6cc8e",
            "instruction": "idiv rdi"
          },
          {
            "addr": "142b6cc91",
            "instruction": "mov rcx, rax"
          },
          {
            "addr": "142b6cc94",
            "instruction": "jmp short loc_142B6CC9C",
            "refs": [
              {
                "addr": "0x142b6cc9c",
                "name": "loc_142B6CC9C"
              }
            ]
          },
          {
            "addr": "142b6cc96",
            "instruction": "xor edx, edx",
            "label": "loc_142B6CC96"
          },
          {
            "addr": "142b6cc98",
            "instruction": "div edi"
          },
          {
            "addr": "142b6cc9a",
            "instruction": "mov ecx, eax"
          },
          {
            "addr": "142b6cc9c",
            "instruction": "imul rax, rdx, 3B9ACA00h",
            "label": "loc_142B6CC9C"
          },
          {
            "addr": "142b6cca3",
            "instruction": "mov rdx, rax"
          },
          {
            "addr": "142b6cca6",
            "instruction": "or rdx, rdi"
          },
          {
            "addr": "142b6cca9",
            "instruction": "shr rdx, 20h"
          },
          {
            "addr": "142b6ccad",
            "instruction": "jz short loc_142B6CCB6",
            "refs": [
              {
                "addr": "0x142b6ccb6",
                "name": "loc_142B6CCB6"
              }
            ]
          },
          {
            "addr": "142b6ccaf",
            "instruction": "cqo"
          },
          {
            "addr": "142b6ccb1",
            "instruction": "idiv rdi"
          },
          {
            "addr": "142b6ccb4",
            "instruction": "jmp short loc_142B6CCBA",
            "refs": [
              {
                "addr": "0x142b6ccba",
                "name": "loc_142B6CCBA"
              }
            ]
          },
          {
            "addr": "142b6ccb6",
            "instruction": "xor edx, edx",
            "label": "loc_142B6CCB6"
          },
          {
            "addr": "142b6ccb8",
            "instruction": "div edi"
          },
          {
            "addr": "142b6ccba",
            "instruction": "imul rdx, rcx, 3B9ACA00h",
            "label": "loc_142B6CCBA"
          },
          {
            "addr": "142b6ccc1",
            "instruction": "add rdx, rax",
            "label": "loc_142B6CCC1"
          },
          {
            "addr": "142b6ccc4",
            "instruction": "mov rdi, [rbp+510h+Src]",
            "label": "loc_142B6CCC4"
          },
          {
            "addr": "142b6cccb",
            "instruction": "mov [rbp+510h+var_470], 1"
          },
          {
            "addr": "142b6ccd2",
            "instruction": "mov [rbp+510h+var_468], rdx"
          },
          {
            "addr": "142b6ccd9",
            "instruction": "mov rcx, cs:off_1538E3C00",
            "refs": [
              {
                "addr": "0x1538e3c00",
                "name": "off_1538E3C00"
              }
            ]
          },
          {
            "addr": "142b6cce0",
            "instruction": "mov rax, [rcx]"
          },
          {
            "addr": "142b6cce3",
            "instruction": "mov rax, [rax+10h]"
          },
          {
            "addr": "142b6cce7",
            "instruction": "mov dl, 2Ch ; ','",
            "label": "loc_142B6CCE7"
          },
          {
            "addr": "142b6cce9",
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
            "addr": "142b6ccef",
            "instruction": "nop"
          },
          {
            "addr": "142b6ccf0",
            "instruction": "mov [rbp+510h+var_71], al",
            "label": "loc_142B6CCF0"
          },
          {
            "addr": "142b6ccf6",
            "instruction": "mov rax, [rdi+1A8h]"
          },
          {
            "addr": "142b6ccfd",
            "instruction": "test rax, rax"
          },
          {
            "addr": "142b6cd00",
            "instruction": "jz short loc_142B6CD68",
            "refs": [
              {
                "addr": "0x142b6cd68",
                "name": "loc_142B6CD68"
              }
            ]
          },
          {
            "addr": "142b6cd02",
            "instruction": "lock inc dword ptr [rax+8]"
          },
          {
            "addr": "142b6cd06",
            "instruction": "mov rax, [rdi+1A0h]"
          },
          {
            "addr": "142b6cd0d",
            "instruction": "test rax, rax"
          },
          {
            "addr": "142b6cd10",
            "instruction": "jz loc_142B6F234",
            "refs": [
              {
                "addr": "0x142b6f234",
                "name": "loc_142B6F234"
              }
            ]
          },
          {
            "addr": "142b6cd16",
            "instruction": "mov rdi, [rdi+1A8h]"
          },
          {
            "addr": "142b6cd1d",
            "instruction": "movaps [rbp+510h+var_160], xmm6"
          },
          {
            "addr": "142b6cd24",
            "instruction": "test rdi, rdi"
          },
          {
            "addr": "142b6cd27",
            "instruction": "jz short loc_142B6CD78",
            "refs": [
              {
                "addr": "0x142b6cd78",
                "name": "loc_142B6CD78"
              }
            ]
          },
          {
            "addr": "142b6cd29",
            "instruction": "lock inc dword ptr [rdi+8]"
          },
          {
            "addr": "142b6cd2d",
            "instruction": "mov qword ptr [rbp+510h+var_160], rax"
          },
          {
            "addr": "142b6cd34",
            "instruction": "mov qword ptr [rbp+510h+var_160+8], rdi"
          },
          {
            "addr": "142b6cd3b",
            "instruction": "lock dec dword ptr [rdi+8]"
          },
          {
            "addr": "142b6cd3f",
            "instruction": "jnz short loc_142B6CD8A",
            "refs": [
              {
                "addr": "0x142b6cd8a",
                "name": "loc_142B6CD8A"
              }
            ]
          },
          {
            "addr": "142b6cd41",
            "instruction": "mov rax, [rdi]"
          },
          {
            "addr": "142b6cd44",
            "instruction": "mov rax, [rax]"
          },
          {
            "addr": "142b6cd47",
            "instruction": "mov rcx, rdi"
          },
          {
            "addr": "142b6cd4a",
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
            "addr": "142b6cd50",
            "instruction": "lock dec dword ptr [rdi+0Ch]"
          },
          {
            "addr": "142b6cd54",
            "instruction": "jnz short loc_142B6CD8A",
            "refs": [
              {
                "addr": "0x142b6cd8a",
                "name": "loc_142B6CD8A"
              }
            ]
          },
          {
            "addr": "142b6cd56",
            "instruction": "mov rax, [rdi]"
          },
          {
            "addr": "142b6cd59",
            "instruction": "mov rax, [rax+8]"
          },
          {
            "addr": "142b6cd5d",
            "instruction": "mov rcx, rdi"
          },
          {
            "addr": "142b6cd60",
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
            "addr": "142b6cd66",
            "instruction": "jmp short loc_142B6CD8A",
            "refs": [
              {
                "addr": "0x142b6cd8a",
                "name": "loc_142B6CD8A"
              }
            ]
          },
          {
            "addr": "142b6cd68",
            "instruction": "mov rax, [rdi+1A0h]",
            "label": "loc_142B6CD68"
          },
          {
            "addr": "142b6cd6f",
            "instruction": "test rax, rax"
          },
          {
            "addr": "142b6cd72",
            "instruction": "jz loc_142B6F234",
            "refs": [
              {
                "addr": "0x142b6f234",
                "name": "loc_142B6F234"
              }
            ]
          },
          {
            "addr": "142b6cd78",
            "instruction": "mov qword ptr [rbp+510h+var_160], rax",
            "label": "loc_142B6CD78"
          },
          {
            "addr": "142b6cd7f",
            "instruction": "mov qword ptr [rbp+510h+var_160+8], 0"
          },
          {
            "addr": "142b6cd8a",
            "instruction": "mov rax, [rbp+510h+Src]",
            "label": "loc_142B6CD8A"
          },
          {
            "addr": "142b6cd91",
            "instruction": "cmp byte ptr [rax+199h], 1"
          },
          {
            "addr": "142b6cd98",
            "instruction": "jnz short loc_142B6CDE0",
            "refs": [
              {
                "addr": "0x142b6cde0",
                "name": "loc_142B6CDE0"
              }
            ]
          },
          {
            "addr": "142b6cd9a",
            "instruction": "mov rsi, [rax+130h]"
          },
          {
            "addr": "142b6cda1",
            "instruction": "mov eax, 1DCD6500h"
          },
          {
            "addr": "142b6cda6",
            "instruction": "add rsi, rax"
          },
          {
            "addr": "142b6cda9",
            "instruction": "call _Query_perf_frequency",
            "refs": [
              {
                "addr": "0x1500ca9b0",
                "name": "_Query_perf_frequency"
              }
            ]
          },
          {
            "addr": "142b6cdae",
            "instruction": "mov rdi, rax"
          },
          {
            "addr": "142b6cdb1",
            "instruction": "call _Query_perf_counter",
            "refs": [
              {
                "addr": "0x1500ca9c0",
                "name": "_Query_perf_counter"
              }
            ]
          },
          {
            "addr": "142b6cdb6",
            "instruction": "cmp rdi, 16E3600h"
          },
          {
            "addr": "142b6cdbd",
            "instruction": "jz loc_142B6ED98",
            "refs": [
              {
                "addr": "0x142b6ed98",
                "name": "loc_142B6ED98"
              }
            ]
          },
          {
            "addr": "142b6cdc3",
            "instruction": "cmp rdi, 989680h"
          },
          {
            "addr": "142b6cdca",
            "instruction": "jnz loc_142B6EDED",
            "refs": [
              {
                "addr": "0x142b6eded",
                "name": "loc_142B6EDED"
              }
            ]
          },
          {
            "addr": "142b6cdd0",
            "instruction": "imul rdx, rax, 64h ; 'd'"
          },
          {
            "addr": "142b6cdd4",
            "instruction": "jmp loc_142B6EE31",
            "refs": [
              {
                "addr": "0x142b6ee31",
                "name": "loc_142B6EE31"
              }
            ]
          },
          {
            "addr": "142b6cde0",
            "instruction": "mov rcx, cs:off_1538E3BF8",
            "label": "loc_142B6CDE0",
            "refs": [
              {
                "addr": "0x1538e3bf8",
                "name": "off_1538E3BF8"
              }
            ]
          },
          {
            "addr": "142b6cde7",
            "instruction": "mov rax, [rcx]"
          },
          {
            "addr": "142b6cdea",
            "instruction": "mov rax, [rax+8]"
          },
          {
            "addr": "142b6cdee",
            "instruction": "mov edx, 18h",
            "label": "loc_142B6CDEE"
          },
          {
            "addr": "142b6cdf3",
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
            "addr": "142b6cdf9",
            "instruction": "nop"
          },
          {
            "addr": "142b6cdfa",
            "instruction": "mov rdi, rax"
          },
          {
            "addr": "142b6cdfd",
            "instruction": "test rax, rax"
          },
          {
            "addr": "142b6ce00",
            "instruction": "jz loc_142B6EF3A",
            "refs": [
              {
                "addr": "0x142b6ef3a",
                "name": "loc_142B6EF3A"
              }
            ]
          },
          {
            "addr": "142b6ce06",
            "instruction": "mov rax, 100000001h",
            "label": "loc_142B6CE06"
          },
          {
            "addr": "142b6ce10",
            "instruction": "mov [rdi+8], rax"
          },
          {
            "addr": "142b6ce14",
            "instruction": "lea rax, off_150270C00",
            "refs": [
              {
                "addr": "0x150270c00",
                "name": "off_150270C00"
              }
            ]
          },
          {
            "addr": "142b6ce1b",
            "instruction": "mov [rdi], rax"
          },
          {
            "addr": "142b6ce1e",
            "instruction": "mov rax, rdi"
          },
          {
            "addr": "142b6ce21",
            "instruction": "add rax, 10h"
          },
          {
            "addr": "142b6ce25",
            "instruction": "mov qword ptr [rdi+10h], 0"
          },
          {
            "addr": "142b6ce2d",
            "instruction": "mov [rbp+510h+var_2A8], rax"
          },
          {
            "addr": "142b6ce34",
            "instruction": "mov [rbp+510h+var_2A0], rdi"
          },
          {
            "addr": "142b6ce3b",
            "instruction": "mov rdi, [rbp+510h+Src]"
          },
          {
            "addr": "142b6ce42",
            "instruction": "lea rax, [rdi+18h]"
          },
          {
            "addr": "142b6ce46",
            "instruction": "mov [rbp+510h+var_300], rax"
          },
          {
            "addr": "142b6ce4d",
            "instruction": "lea rax, [rdi+168h]"
          },
          {
            "addr": "142b6ce54",
            "instruction": "mov [rbp+510h+var_320], rax"
          },
          {
            "addr": "142b6ce5b",
            "instruction": "mov [rbp+510h+var_61], 1"
          },
          {
            "addr": "142b6ce62",
            "instruction": "jmp short loc_142B6CE8F",
            "refs": [
              {
                "addr": "0x142b6ce8f",
                "name": "loc_142B6CE8F"
              }
            ]
          },
          {
            "addr": "142b6ce70",
            "instruction": "add rax, 28h ; '('",
            "label": "loc_142B6CE70"
          },
          {
            "addr": "142b6ce74",
            "instruction": "mov rdx, rax"
          },
          {
            "addr": "142b6ce77",
            "instruction": "mov rcx, r8"
          },
          {
            "addr": "142b6ce7a",
            "instruction": "call sub_1500BAE10",
            "label": "loc_142B6CE7A",
            "refs": [
              {
                "addr": "0x1500bae10",
                "name": "sub_1500BAE10"
              }
            ]
          },
          {
            "addr": "142b6ce7f",
            "instruction": "test r14d, r14d",
            "label": "loc_142B6CE7F"
          },
          {
            "addr": "142b6ce82",
            "instruction": "lea r14, [rbp+510h+var_200+8]"
          }
        ],
        "stack_frame": [
          {
            "name": "var_5E8",
            "offset": "0x150",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_580",
            "offset": "0x1b8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "Reserved",
            "offset": "0x1c8",
            "size": "0x8",
            "type": "uintptr_t"
          },
          {
            "name": "var_568",
            "offset": "0x1d0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_560",
            "offset": "0x1d8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_558",
            "offset": "0x1e0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_550",
            "offset": "0x1e8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_548",
            "offset": "0x1f0",
            "size": "0x4",
            "type": "_DWORD"
          },
          {
            "name": "var_540",
            "offset": "0x1f8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_538",
            "offset": "0x200",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_530",
            "offset": "0x208",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_528",
            "offset": "0x210",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_516",
            "offset": "0x222",
            "size": "0x2",
            "type": "_WORD"
          },
          {
            "name": "var_514",
            "offset": "0x224",
            "size": "0x4",
            "type": "_DWORD"
          },
          {
            "name": "var_510",
            "offset": "0x228",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_498",
            "offset": "0x2a0",
            "size": "0x4",
            "type": "_DWORD"
          },
          {
            "name": "var_490",
            "offset": "0x2a8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_488",
            "offset": "0x2b0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_480",
            "offset": "0x2b8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_470",
            "offset": "0x2c8",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_468",
            "offset": "0x2d0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_460",
            "offset": "0x2d8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_458",
            "offset": "0x2e0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_450",
            "offset": "0x2e8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_448",
            "offset": "0x2f0",
            "size": "0x4",
            "type": "_DWORD"
          },
          {
            "name": "var_440",
            "offset": "0x2f8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_438",
            "offset": "0x300",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_430",
            "offset": "0x308",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_428",
            "offset": "0x310",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_420",
            "offset": "0x318",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_418",
            "offset": "0x320",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_410",
            "offset": "0x328",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_400",
            "offset": "0x338",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_3F0",
            "offset": "0x348",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_3E0",
            "offset": "0x358",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_3D0",
            "offset": "0x368",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_3C8",
            "offset": "0x370",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_3C0",
            "offset": "0x378",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_3B8",
            "offset": "0x380",
            "size": "0x18",
            "type": "char[24]"
          },
          {
            "name": "var_3A0",
            "offset": "0x398",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_398",
            "offset": "0x3a0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_390",
            "offset": "0x3a8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_388",
            "offset": "0x3b0",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_380",
            "offset": "0x3b8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_378",
            "offset": "0x3c0",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_368",
            "offset": "0x3d0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_360",
            "offset": "0x3d8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_358",
            "offset": "0x3e0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_350",
            "offset": "0x3e8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_348",
            "offset": "0x3f0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_340",
            "offset": "0x3f8",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_338",
            "offset": "0x400",
            "size": "0x8",
            "type": "char[8]"
          },
          {
            "name": "var_330",
            "offset": "0x408",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_320",
            "offset": "0x418",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_318",
            "offset": "0x420",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_310",
            "offset": "0x428",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_308",
            "offset": "0x430",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_300",
            "offset": "0x438",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2F8",
            "offset": "0x440",
            "size": "0x8",
            "type": "_Mtx_t"
          },
          {
            "name": "var_2F0",
            "offset": "0x448",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_2E0",
            "offset": "0x458",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_2C8",
            "offset": "0x470",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2C0",
            "offset": "0x478",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_2B0",
            "offset": "0x488",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_2A8",
            "offset": "0x490",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2A0",
            "offset": "0x498",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_298",
            "offset": "0x4a0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_290",
            "offset": "0x4a8",
            "size": "0x10",
            "type": "void *[2]"
          },
          {
            "name": "var_280",
            "offset": "0x4b8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_270",
            "offset": "0x4c8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_260",
            "offset": "0x4d8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_250",
            "offset": "0x4e8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_240",
            "offset": "0x4f8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_230",
            "offset": "0x508",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "SRWLock",
            "offset": "0x518",
            "size": "0x10",
            "type": "PSRWLOCK[2]"
          },
          {
            "name": "var_210",
            "offset": "0x528",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_200",
            "offset": "0x538",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_1F0",
            "offset": "0x548",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_1E0",
            "offset": "0x558",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_1D0",
            "offset": "0x568",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_170",
            "offset": "0x5c8",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_168",
            "offset": "0x5d0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_160",
            "offset": "0x5d8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_150",
            "offset": "0x5e8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_140",
            "offset": "0x5f8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_128",
            "offset": "0x610",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_120",
            "offset": "0x618",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_110",
            "offset": "0x628",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_108",
            "offset": "0x630",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_100",
            "offset": "0x638",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_F8",
            "offset": "0x640",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_F0",
            "offset": "0x648",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_E0",
            "offset": "0x658",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_D0",
            "offset": "0x668",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_C0",
            "offset": "0x678",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_B0",
            "offset": "0x688",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_9C",
            "offset": "0x69c",
            "size": "0x4",
            "type": "_DWORD"
          },
          {
            "name": "var_98",
            "offset": "0x6a0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_90",
            "offset": "0x6a8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_84",
            "offset": "0x6b4",
            "size": "0x4",
            "type": "_DWORD"
          },
          {
            "name": "var_80",
            "offset": "0x6b8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_72",
            "offset": "0x6c6",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_71",
            "offset": "0x6c7",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "Src",
            "offset": "0x6c8",
            "size": "0x8",
            "type": "void *"
          },
          {
            "name": "var_61",
            "offset": "0x6d7",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_60",
            "offset": "0x6d8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_50",
            "offset": "0x6e8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "__saved_registers",
            "offset": "0x738",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "__return_address",
            "offset": "0x740",
            "size": "0x8",
            "type": "_UNKNOWN *"
          },
          {
            "name": "arg_8",
            "offset": "0x750",
            "size": "0x8",
            "type": "_QWORD"
          }
        ],
        "return_type": "int",
        "arguments": [
          {
            "name": "arg0",
            "type": "__int64 *"
          },
          {
            "name": "arg1",
            "type": "__m128i *"
          }
        ]
      },
      "instruction_count": 300,
      "total_instructions": null,
      "cursor": {
        "next": 300
      }
    },
    {
      "addr": "0x142B6C910",
      "asm": {
        "name": "sub_142B6C910",
        "start_ea": "0x142b6c910",
        "segment": ".text",
        "lines": [
          {
            "addr": "142b6ce89",
            "instruction": "jz loc_142B6D762",
            "refs": [
              {
                "addr": "0x142b6d762",
                "name": "loc_142B6D762"
              }
            ]
          },
          {
            "addr": "142b6ce8f",
            "instruction": "cmp qword ptr [rdi+160h], 0",
            "label": "loc_142B6CE8F"
          },
          {
            "addr": "142b6ce97",
            "instruction": "jz loc_142B6D020",
            "refs": [
              {
                "addr": "0x142b6d020",
                "name": "loc_142B6D020"
              }
            ]
          },
          {
            "addr": "142b6ce9d",
            "instruction": "mov rax, [rdi+158h]"
          },
          {
            "addr": "142b6cea4",
            "instruction": "mov rcx, [rdi+148h]"
          },
          {
            "addr": "142b6ceab",
            "instruction": "mov rdx, [rdi+150h]"
          },
          {
            "addr": "142b6ceb2",
            "instruction": "lea r8, [rdx-1]"
          },
          {
            "addr": "142b6ceb6",
            "instruction": "and r8, rax"
          },
          {
            "addr": "142b6ceb9",
            "instruction": "mov rsi, [rcx+r8*8]"
          },
          {
            "addr": "142b6cebd",
            "instruction": "cmp rbx, rsi"
          },
          {
            "addr": "142b6cec0",
            "instruction": "jz loc_142B6CF5F",
            "refs": [
              {
                "addr": "0x142b6cf5f",
                "name": "loc_142B6CF5F"
              }
            ]
          },
          {
            "addr": "142b6cec6",
            "instruction": "mov rax, [r15+168h]"
          },
          {
            "addr": "142b6cecd",
            "instruction": "cmp rax, 10h"
          },
          {
            "addr": "142b6ced1",
            "instruction": "jb short loc_142B6CF07",
            "refs": [
              {
                "addr": "0x142b6cf07",
                "name": "loc_142B6CF07"
              }
            ]
          },
          {
            "addr": "142b6ced3",
            "instruction": "mov rcx, [rbx]"
          },
          {
            "addr": "142b6ced6",
            "instruction": "lea rdx, [rax+1]"
          },
          {
            "addr": "142b6ceda",
            "instruction": "cmp rdx, 1000h"
          },
          {
            "addr": "142b6cee1",
            "instruction": "jb short loc_142B6CF02",
            "refs": [
              {
                "addr": "0x142b6cf02",
                "name": "loc_142B6CF02"
              }
            ]
          },
          {
            "addr": "142b6cee3",
            "instruction": "mov r8, [rcx-8]"
          },
          {
            "addr": "142b6cee7",
            "instruction": "add rcx, 0FFFFFFFFFFFFFFF8h"
          },
          {
            "addr": "142b6ceeb",
            "instruction": "sub rcx, r8"
          },
          {
            "addr": "142b6ceee",
            "instruction": "cmp rcx, 20h ; ' '"
          },
          {
            "addr": "142b6cef2",
            "instruction": "jnb loc_142B6F239",
            "refs": [
              {
                "addr": "0x142b6f239",
                "name": "loc_142B6F239"
              }
            ]
          },
          {
            "addr": "142b6cef8",
            "instruction": "add rax, 28h ; '('"
          },
          {
            "addr": "142b6cefc",
            "instruction": "mov rdx, rax"
          },
          {
            "addr": "142b6ceff",
            "instruction": "mov rcx, r8"
          },
          {
            "addr": "142b6cf02",
            "instruction": "call sub_1500BAE10",
            "label": "loc_142B6CF02",
            "refs": [
              {
                "addr": "0x1500bae10",
                "name": "sub_1500BAE10"
              }
            ]
          },
          {
            "addr": "142b6cf07",
            "instruction": "mov qword ptr [r15+160h], 0",
            "label": "loc_142B6CF07"
          },
          {
            "addr": "142b6cf12",
            "instruction": "mov qword ptr [r15+168h], 0Fh"
          },
          {
            "addr": "142b6cf1d",
            "instruction": "mov byte ptr [r15+150h], 0"
          },
          {
            "addr": "142b6cf25",
            "instruction": "movdqu xmm0, xmmword ptr [rsi]"
          },
          {
            "addr": "142b6cf29",
            "instruction": "movdqu xmm1, xmmword ptr [rsi+10h]"
          },
          {
            "addr": "142b6cf2e",
            "instruction": "movdqu xmmword ptr [rbx+10h], xmm1"
          },
          {
            "addr": "142b6cf33",
            "instruction": "movdqu xmmword ptr [rbx], xmm0"
          },
          {
            "addr": "142b6cf37",
            "instruction": "mov qword ptr [rsi+10h], 0"
          },
          {
            "addr": "142b6cf3f",
            "instruction": "mov qword ptr [rsi+18h], 0Fh"
          },
          {
            "addr": "142b6cf47",
            "instruction": "mov byte ptr [rsi], 0"
          },
          {
            "addr": "142b6cf4a",
            "instruction": "mov rax, [rdi+158h]"
          },
          {
            "addr": "142b6cf51",
            "instruction": "mov rcx, [rdi+148h]"
          },
          {
            "addr": "142b6cf58",
            "instruction": "mov rdx, [rdi+150h]"
          },
          {
            "addr": "142b6cf5f",
            "instruction": "mov r8, [rbp+510h+var_2A8]",
            "label": "loc_142B6CF5F"
          },
          {
            "addr": "142b6cf66",
            "instruction": "test r8, r8"
          },
          {
            "addr": "142b6cf69",
            "instruction": "jz short loc_142B6CF91",
            "refs": [
              {
                "addr": "0x142b6cf91",
                "name": "loc_142B6CF91"
              }
            ]
          },
          {
            "addr": "142b6cf6b",
            "instruction": "dec rdx"
          },
          {
            "addr": "142b6cf6e",
            "instruction": "and rdx, rax"
          },
          {
            "addr": "142b6cf71",
            "instruction": "mov rax, [rcx+rdx*8]"
          },
          {
            "addr": "142b6cf75",
            "instruction": "mov rax, [rax+20h]"
          },
          {
            "addr": "142b6cf79",
            "instruction": "mov [r8], rax"
          },
          {
            "addr": "142b6cf7c",
            "instruction": "mov rax, [rdi+158h]"
          },
          {
            "addr": "142b6cf83",
            "instruction": "mov rcx, [rdi+148h]"
          },
          {
            "addr": "142b6cf8a",
            "instruction": "mov rdx, [rdi+150h]"
          },
          {
            "addr": "142b6cf91",
            "instruction": "dec rdx",
            "label": "loc_142B6CF91"
          },
          {
            "addr": "142b6cf94",
            "instruction": "and rdx, rax"
          },
          {
            "addr": "142b6cf97",
            "instruction": "mov rsi, [rcx+rdx*8]"
          },
          {
            "addr": "142b6cf9b",
            "instruction": "mov rax, [rsi+18h]"
          },
          {
            "addr": "142b6cf9f",
            "instruction": "cmp rax, 10h"
          },
          {
            "addr": "142b6cfa3",
            "instruction": "jb short loc_142B6CFD9",
            "refs": [
              {
                "addr": "0x142b6cfd9",
                "name": "loc_142B6CFD9"
              }
            ]
          },
          {
            "addr": "142b6cfa5",
            "instruction": "mov rcx, [rsi]"
          },
          {
            "addr": "142b6cfa8",
            "instruction": "lea rdx, [rax+1]"
          },
          {
            "addr": "142b6cfac",
            "instruction": "cmp rdx, 1000h"
          },
          {
            "addr": "142b6cfb3",
            "instruction": "jb short loc_142B6CFD4",
            "refs": [
              {
                "addr": "0x142b6cfd4",
                "name": "loc_142B6CFD4"
              }
            ]
          },
          {
            "addr": "142b6cfb5",
            "instruction": "mov r8, [rcx-8]"
          },
          {
            "addr": "142b6cfb9",
            "instruction": "add rcx, 0FFFFFFFFFFFFFFF8h"
          },
          {
            "addr": "142b6cfbd",
            "instruction": "sub rcx, r8"
          },
          {
            "addr": "142b6cfc0",
            "instruction": "cmp rcx, 20h ; ' '"
          },
          {
            "addr": "142b6cfc4",
            "instruction": "jnb loc_142B6F239",
            "refs": [
              {
                "addr": "0x142b6f239",
                "name": "loc_142B6F239"
              }
            ]
          },
          {
            "addr": "142b6cfca",
            "instruction": "add rax, 28h ; '('"
          },
          {
            "addr": "142b6cfce",
            "instruction": "mov rdx, rax"
          },
          {
            "addr": "142b6cfd1",
            "instruction": "mov rcx, r8"
          },
          {
            "addr": "142b6cfd4",
            "instruction": "call sub_1500BAE10",
            "label": "loc_142B6CFD4",
            "refs": [
              {
                "addr": "0x1500bae10",
                "name": "sub_1500BAE10"
              }
            ]
          },
          {
            "addr": "142b6cfd9",
            "instruction": "mov qword ptr [rsi+10h], 0",
            "label": "loc_142B6CFD9"
          },
          {
            "addr": "142b6cfe1",
            "instruction": "mov qword ptr [rsi+18h], 0Fh"
          },
          {
            "addr": "142b6cfe9",
            "instruction": "mov byte ptr [rsi], 0"
          },
          {
            "addr": "142b6cfec",
            "instruction": "mov rax, [rdi+158h]"
          },
          {
            "addr": "142b6cff3",
            "instruction": "inc rax"
          },
          {
            "addr": "142b6cff6",
            "instruction": "dec qword ptr [rdi+160h]"
          },
          {
            "addr": "142b6cffd",
            "instruction": "mov ecx, 0"
          },
          {
            "addr": "142b6d002",
            "instruction": "cmovnz rcx, rax"
          },
          {
            "addr": "142b6d006",
            "instruction": "mov [rdi+158h], rcx"
          },
          {
            "addr": "142b6d00d",
            "instruction": "mov rdi, [r15+160h]"
          },
          {
            "addr": "142b6d014",
            "instruction": "jmp short loc_142B6D074",
            "refs": [
              {
                "addr": "0x142b6d074",
                "name": "loc_142B6D074"
              }
            ]
          },
          {
            "addr": "142b6d020",
            "instruction": "mov rcx, [rdi+118h]",
            "label": "loc_142B6D020"
          },
          {
            "addr": "142b6d027",
            "instruction": "mov rax, [rcx]"
          },
          {
            "addr": "142b6d02a",
            "instruction": "mov rax, [rax+40h]"
          },
          {
            "addr": "142b6d02e",
            "instruction": "mov rdx, rbx",
            "label": "loc_142B6D02E"
          },
          {
            "addr": "142b6d031",
            "instruction": "lea r8, [rbp+510h+var_2A8]"
          },
          {
            "addr": "142b6d038",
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
            "addr": "142b6d03e",
            "instruction": "nop"
          },
          {
            "addr": "142b6d03f",
            "instruction": "mov rdi, [r15+160h]"
          },
          {
            "addr": "142b6d046",
            "instruction": "test rdi, rdi"
          },
          {
            "addr": "142b6d049",
            "instruction": "mov ecx, eax"
          },
          {
            "addr": "142b6d04b",
            "instruction": "mov edx, 2"
          },
          {
            "addr": "142b6d050",
            "instruction": "cmovz ecx, edx"
          },
          {
            "addr": "142b6d053",
            "instruction": "test eax, eax"
          },
          {
            "addr": "142b6d055",
            "instruction": "cmovnz ecx, eax"
          },
          {
            "addr": "142b6d058",
            "instruction": "test ecx, ecx"
          },
          {
            "addr": "142b6d05a",
            "instruction": "jnz loc_142B6D76B",
            "refs": [
              {
                "addr": "0x142b6d76b",
                "name": "loc_142B6D76B"
              }
            ]
          },
          {
            "addr": "142b6d060",
            "instruction": "mov rax, [rbp+510h+Src]"
          },
          {
            "addr": "142b6d067",
            "instruction": "cmp byte ptr [rax+198h], 0"
          },
          {
            "addr": "142b6d06e",
            "instruction": "jnz loc_142B6D76B",
            "refs": [
              {
                "addr": "0x142b6d76b",
                "name": "loc_142B6D76B"
              }
            ]
          },
          {
            "addr": "142b6d074",
            "instruction": "cmp qword ptr [r15+168h], 10h",
            "label": "loc_142B6D074"
          },
          {
            "addr": "142b6d07c",
            "instruction": "mov rax, rbx"
          },
          {
            "addr": "142b6d07f",
            "instruction": "lea rcx, [rbp+510h+SRWLock]"
          },
          {
            "addr": "142b6d086",
            "instruction": "lea rsi, [rbp+510h+var_F0]"
          },
          {
            "addr": "142b6d08d",
            "instruction": "jb short loc_142B6D096",
            "refs": [
              {
                "addr": "0x142b6d096",
                "name": "loc_142B6D096"
              }
            ]
          },
          {
            "addr": "142b6d08f",
            "instruction": "mov rax, [r15+150h]"
          },
          {
            "addr": "142b6d096",
            "instruction": "lea rdx, off_150286938",
            "label": "loc_142B6D096",
            "refs": [
              {
                "addr": "0x150286938",
                "name": "off_150286938"
              }
            ]
          },
          {
            "addr": "142b6d09d",
            "instruction": "mov [rbp+510h+SRWLock], rdx"
          },
          {
            "addr": "142b6d0a4",
            "instruction": "movups xmmword ptr [r14-20h], xmm6"
          },
          {
            "addr": "142b6d0a9",
            "instruction": "mov qword ptr [r14-10h], 0"
          },
          {
            "addr": "142b6d0b1",
            "instruction": "mov qword ptr [rbp+510h+var_200], 0Fh"
          },
          {
            "addr": "142b6d0bc",
            "instruction": "mov qword ptr [rbp+510h+var_200+8], rax"
          },
          {
            "addr": "142b6d0c3",
            "instruction": "mov qword ptr [rbp+510h+var_1F0], rdi"
          },
          {
            "addr": "142b6d0ca",
            "instruction": "mov qword ptr [rbp+510h+var_1F0+8], 0"
          },
          {
            "addr": "142b6d0d5",
            "instruction": "mov [rbp+510h+var_1E0], 0"
          },
          {
            "addr": "142b6d0dc",
            "instruction": "mov rdx, rsi",
            "label": "loc_142B6D0DC"
          },
          {
            "addr": "142b6d0df",
            "instruction": "call sub_141112350",
            "refs": [
              {
                "addr": "0x141112350",
                "name": "sub_141112350"
              }
            ]
          },
          {
            "addr": "142b6d0e4",
            "instruction": "nop"
          },
          {
            "addr": "142b6d0e5",
            "instruction": "mov rax, 519E474F45506179h"
          },
          {
            "addr": "142b6d0ef",
            "instruction": "mov qword ptr [rbp+510h+var_150], rax"
          },
          {
            "addr": "142b6d0f6",
            "instruction": "lea rax, asc_150B8482D+0Fh; \"-\""
          },
          {
            "addr": "142b6d0fd",
            "instruction": "mov qword ptr [rbp+510h+var_150+8], rax"
          },
          {
            "addr": "142b6d104",
            "instruction": "mov qword ptr [rbp+510h+var_140], 1"
          },
          {
            "addr": "142b6d10f",
            "instruction": "mov dword ptr [rbp+510h+var_140+8], 0A7h"
          },
          {
            "addr": "142b6d119",
            "instruction": "lea rax, sub_1408E3B90",
            "refs": [
              {
                "addr": "0x1408e3b90",
                "name": "sub_1408E3B90"
              }
            ]
          },
          {
            "addr": "142b6d120",
            "instruction": "mov qword ptr [rbp+510h+var_270], rax"
          },
          {
            "addr": "142b6d127",
            "instruction": "lea rax, sub_140CE7750",
            "refs": [
              {
                "addr": "0x140ce7750",
                "name": "sub_140CE7750"
              }
            ]
          },
          {
            "addr": "142b6d12e",
            "instruction": "mov qword ptr [rbp+510h+var_270+8], rax"
          },
          {
            "addr": "142b6d135",
            "instruction": "lea rax, [rbp+510h+var_150]"
          },
          {
            "addr": "142b6d13c",
            "instruction": "mov [rsp+590h+Reserved], rax"
          },
          {
            "addr": "142b6d141",
            "instruction": "mov rcx, rsi"
          },
          {
            "addr": "142b6d144",
            "instruction": "mov edx, 2"
          },
          {
            "addr": "142b6d149",
            "instruction": "mov r8d, 2Dh ; '-'"
          },
          {
            "addr": "142b6d14f",
            "instruction": "lea r9, [rbp+510h+var_270]"
          },
          {
            "addr": "142b6d156",
            "instruction": "call sub_140CE7680",
            "refs": [
              {
                "addr": "0x140ce7680",
                "name": "sub_140CE7680"
              }
            ]
          },
          {
            "addr": "142b6d15b",
            "instruction": "movzx edi, byte ptr [rax+40h]"
          },
          {
            "addr": "142b6d15f",
            "instruction": "mov esi, [rax]"
          },
          {
            "addr": "142b6d161",
            "instruction": "cmp [rbp+510h+var_B0], 0"
          },
          {
            "addr": "142b6d168",
            "instruction": "jnz loc_142B6D212",
            "refs": [
              {
                "addr": "0x142b6d212",
                "name": "loc_142B6D212"
              }
            ]
          },
          {
            "addr": "142b6d16e",
            "instruction": "mov r12, qword ptr [rbp+510h+var_D0+8]"
          },
          {
            "addr": "142b6d175",
            "instruction": "test r12, r12"
          },
          {
            "addr": "142b6d178",
            "instruction": "jz loc_142B6D206",
            "refs": [
              {
                "addr": "0x142b6d206",
                "name": "loc_142B6D206"
              }
            ]
          },
          {
            "addr": "142b6d17e",
            "instruction": "mov rbx, qword ptr [rbp+510h+var_C0]"
          },
          {
            "addr": "142b6d185",
            "instruction": "lea r14, [rbp+510h+var_D0+8]"
          },
          {
            "addr": "142b6d18c",
            "instruction": "cmp r12, rbx"
          },
          {
            "addr": "142b6d18f",
            "instruction": "jz short loc_142B6D1BB",
            "refs": [
              {
                "addr": "0x142b6d1bb",
                "name": "loc_142B6D1BB"
              }
            ]
          },
          {
            "addr": "142b6d191",
            "instruction": "nop word ptr [rax+rax+00000000h]"
          },
          {
            "addr": "142b6d1a0",
            "instruction": "mov rcx, r14",
            "label": "loc_142B6D1A0"
          },
          {
            "addr": "142b6d1a3",
            "instruction": "mov rdx, r12"
          },
          {
            "addr": "142b6d1a6",
            "instruction": "call sub_1408D8380",
            "refs": [
              {
                "addr": "0x1408d8380",
                "name": "sub_1408D8380"
              }
            ]
          },
          {
            "addr": "142b6d1ab",
            "instruction": "add r12, 40h ; '@'"
          },
          {
            "addr": "142b6d1af",
            "instruction": "cmp r12, rbx"
          },
          {
            "addr": "142b6d1b2",
            "instruction": "jnz short loc_142B6D1A0",
            "refs": [
              {
                "addr": "0x142b6d1a0",
                "name": "loc_142B6D1A0"
              }
            ]
          },
          {
            "addr": "142b6d1b4",
            "instruction": "mov r12, qword ptr [rbp+510h+var_D0+8]"
          },
          {
            "addr": "142b6d1bb",
            "instruction": "mov rdx, qword ptr [rbp+510h+var_C0+8]",
            "label": "loc_142B6D1BB"
          },
          {
            "addr": "142b6d1c2",
            "instruction": "sub rdx, r12"
          },
          {
            "addr": "142b6d1c5",
            "instruction": "cmp rdx, 1000h"
          },
          {
            "addr": "142b6d1cc",
            "instruction": "mov rbx, [rbp+510h+var_90]"
          },
          {
            "addr": "142b6d1d3",
            "instruction": "jb short loc_142B6D1F2",
            "refs": [
              {
                "addr": "0x142b6d1f2",
                "name": "loc_142B6D1F2"
              }
            ]
          },
          {
            "addr": "142b6d1d5",
            "instruction": "mov rax, [r12-8]"
          },
          {
            "addr": "142b6d1da",
            "instruction": "add r12, 0FFFFFFFFFFFFFFF8h"
          },
          {
            "addr": "142b6d1de",
            "instruction": "sub r12, rax"
          },
          {
            "addr": "142b6d1e1",
            "instruction": "cmp r12, 20h ; ' '"
          },
          {
            "addr": "142b6d1e5",
            "instruction": "jnb loc_142B6F239",
            "refs": [
              {
                "addr": "0x142b6f239",
                "name": "loc_142B6F239"
              }
            ]
          },
          {
            "addr": "142b6d1eb",
            "instruction": "or rdx, 27h"
          },
          {
            "addr": "142b6d1ef",
            "instruction": "mov r12, rax"
          },
          {
            "addr": "142b6d1f2",
            "instruction": "mov rcx, r12",
            "label": "loc_142B6D1F2"
          },
          {
            "addr": "142b6d1f5",
            "instruction": "call sub_1500BAE10",
            "refs": [
              {
                "addr": "0x1500bae10",
                "name": "sub_1500BAE10"
              }
            ]
          },
          {
            "addr": "142b6d1fa",
            "instruction": "movups xmmword ptr [r14], xmm6"
          },
          {
            "addr": "142b6d1fe",
            "instruction": "mov qword ptr [r14+10h], 0"
          },
          {
            "addr": "142b6d206",
            "instruction": "lea rcx, [rbp+510h+var_E0]",
            "label": "loc_142B6D206"
          },
          {
            "addr": "142b6d20d",
            "instruction": "call sub_1408D8440",
            "refs": [
              {
                "addr": "0x1408d8440",
                "name": "sub_1408D8440"
              }
            ]
          },
          {
            "addr": "142b6d212",
            "instruction": "and esi, 3FFh",
            "label": "loc_142B6D212"
          },
          {
            "addr": "142b6d218",
            "instruction": "cmp esi, 88h"
          },
          {
            "addr": "142b6d21e",
            "instruction": "setz al"
          },
          {
            "addr": "142b6d221",
            "instruction": "and dil, al"
          },
          {
            "addr": "142b6d224",
            "instruction": "mov r14d, 1"
          },
          {
            "addr": "142b6d22a",
            "instruction": "mov ecx, edi"
          },
          {
            "addr": "142b6d22c",
            "instruction": "shl r14d, cl"
          },
          {
            "addr": "142b6d22f",
            "instruction": "mov rax, [rbp+510h+Src]"
          },
          {
            "addr": "142b6d236",
            "instruction": "and r14d, [rax+138h]"
          },
          {
            "addr": "142b6d23d",
            "instruction": "jz loc_142B6D2E1",
            "refs": [
              {
                "addr": "0x142b6d2e1",
                "name": "loc_142B6D2E1"
              }
            ]
          },
          {
            "addr": "142b6d243",
            "instruction": "movzx eax, dil"
          },
          {
            "addr": "142b6d247",
            "instruction": "lea rax, [rax+rax*2]"
          },
          {
            "addr": "142b6d24b",
            "instruction": "mov rdx, [rbp+510h+var_320]"
          },
          {
            "addr": "142b6d252",
            "instruction": "lea r8, [rdx+rax*8]"
          },
          {
            "addr": "142b6d256",
            "instruction": "movdqu xmm0, xmmword ptr [rbx]"
          },
          {
            "addr": "142b6d25a",
            "instruction": "movdqu xmm1, xmmword ptr [rbx+10h]"
          },
          {
            "addr": "142b6d25f",
            "instruction": "movdqa [rbp+510h+var_E0], xmm1"
          },
          {
            "addr": "142b6d267",
            "instruction": "movdqa [rbp+510h+var_F0], xmm0"
          },
          {
            "addr": "142b6d26f",
            "instruction": "mov qword ptr [r15+160h], 0"
          },
          {
            "addr": "142b6d27a",
            "instruction": "mov qword ptr [r15+168h], 0Fh"
          },
          {
            "addr": "142b6d285",
            "instruction": "mov byte ptr [r15+150h], 0"
          },
          {
            "addr": "142b6d28d",
            "instruction": "mov rcx, [rbp+510h+var_2A8]"
          },
          {
            "addr": "142b6d294",
            "instruction": "mov rbx, [rcx]"
          },
          {
            "addr": "142b6d297",
            "instruction": "mov qword ptr [rbp+510h+var_D0], rbx"
          },
          {
            "addr": "142b6d29e",
            "instruction": "mov r13, [rdx+rax*8+8]"
          },
          {
            "addr": "142b6d2a3",
            "instruction": "cmp r13, [rdx+rax*8+10h]"
          },
          {
            "addr": "142b6d2a8",
            "instruction": "jz loc_142B6D340",
            "refs": [
              {
                "addr": "0x142b6d340",
                "name": "loc_142B6D340"
              }
            ]
          },
          {
            "addr": "142b6d2ae",
            "instruction": "movdqa xmm0, [rbp+510h+var_F0]"
          },
          {
            "addr": "142b6d2b6",
            "instruction": "movdqa xmm1, [rbp+510h+var_E0]"
          },
          {
            "addr": "142b6d2be",
            "instruction": "movdqu xmmword ptr [r13+10h], xmm1"
          },
          {
            "addr": "142b6d2c4",
            "instruction": "movdqu xmmword ptr [r13+0], xmm0"
          },
          {
            "addr": "142b6d2ca",
            "instruction": "mov [r13+20h], rbx"
          },
          {
            "addr": "142b6d2ce",
            "instruction": "add qword ptr [r8+8], 28h ; '('"
          },
          {
            "addr": "142b6d2d3",
            "instruction": "mov rbx, [rbp+510h+var_90]"
          },
          {
            "addr": "142b6d2da",
            "instruction": "lea r13, [rbp+510h+var_128]"
          },
          {
            "addr": "142b6d2e1",
            "instruction": "lea rax, off_150286938",
            "label": "loc_142B6D2E1",
            "refs": [
              {
                "addr": "0x150286938",
                "name": "off_150286938"
              }
            ]
          },
          {
            "addr": "142b6d2e8",
            "instruction": "mov [rbp+510h+SRWLock], rax"
          },
          {
            "addr": "142b6d2ef",
            "instruction": "mov rax, qword ptr [rbp+510h+var_200]"
          },
          {
            "addr": "142b6d2f6",
            "instruction": "cmp rax, 10h"
          },
          {
            "addr": "142b6d2fa",
            "instruction": "mov rdi, [rbp+510h+Src]"
          },
          {
            "addr": "142b6d301",
            "instruction": "jb loc_142B6CE7F",
            "refs": [
              {
                "addr": "0x142b6ce7f",
                "name": "loc_142B6CE7F"
              }
            ]
          },
          {
            "addr": "142b6d307",
            "instruction": "mov rcx, [rbp+510h+SRWLock+8]"
          },
          {
            "addr": "142b6d30e",
            "instruction": "lea rdx, [rax+1]"
          },
          {
            "addr": "142b6d312",
            "instruction": "cmp rdx, 1000h"
          },
          {
            "addr": "142b6d319",
            "instruction": "jb loc_142B6CE7A",
            "refs": [
              {
                "addr": "0x142b6ce7a",
                "name": "loc_142B6CE7A"
              }
            ]
          },
          {
            "addr": "142b6d31f",
            "instruction": "mov r8, [rcx-8]"
          },
          {
            "addr": "142b6d323",
            "instruction": "add rcx, 0FFFFFFFFFFFFFFF8h"
          },
          {
            "addr": "142b6d327",
            "instruction": "sub rcx, r8"
          },
          {
            "addr": "142b6d32a",
            "instruction": "cmp rcx, 20h ; ' '"
          },
          {
            "addr": "142b6d32e",
            "instruction": "jb loc_142B6CE70",
            "refs": [
              {
                "addr": "0x142b6ce70",
                "name": "loc_142B6CE70"
              }
            ]
          },
          {
            "addr": "142b6d334",
            "instruction": "jmp loc_142B6F239",
            "refs": [
              {
                "addr": "0x142b6f239",
                "name": "loc_142B6F239"
              }
            ]
          },
          {
            "addr": "142b6d340",
            "instruction": "mov rsi, r13",
            "label": "loc_142B6D340"
          },
          {
            "addr": "142b6d343",
            "instruction": "mov [rbp+510h+var_80], r8"
          },
          {
            "addr": "142b6d34a",
            "instruction": "sub rsi, [r8]"
          },
          {
            "addr": "142b6d34d",
            "instruction": "mov rax, rsi"
          },
          {
            "addr": "142b6d350",
            "instruction": "sar rax, 3"
          },
          {
            "addr": "142b6d354",
            "instruction": "mov rcx, 0CCCCCCCCCCCCCCCDh"
          },
          {
            "addr": "142b6d35e",
            "instruction": "imul rax, rcx"
          },
          {
            "addr": "142b6d362",
            "instruction": "lea r8, [rax+1]"
          },
          {
            "addr": "142b6d366",
            "instruction": "mov r15, rax"
          },
          {
            "addr": "142b6d369",
            "instruction": "shr r15, 1"
          },
          {
            "addr": "142b6d36c",
            "instruction": "mov rdx, 666666666666666h"
          },
          {
            "addr": "142b6d376",
            "instruction": "mov rcx, rdx"
          },
          {
            "addr": "142b6d379",
            "instruction": "sub rcx, r15"
          },
          {
            "addr": "142b6d37c",
            "instruction": "add r15, rax"
          },
          {
            "addr": "142b6d37f",
            "instruction": "cmp r15, r8"
          },
          {
            "addr": "142b6d382",
            "instruction": "cmovbe r15, r8"
          },
          {
            "addr": "142b6d386",
            "instruction": "cmp rax, rcx"
          },
          {
            "addr": "142b6d389",
            "instruction": "cmova r15, rdx"
          },
          {
            "addr": "142b6d38d",
            "instruction": "mov rax, 666666666666667h"
          },
          {
            "addr": "142b6d397",
            "instruction": "cmp r15, rax"
          },
          {
            "addr": "142b6d39a",
            "instruction": "jnb loc_142B6F253",
            "refs": [
              {
                "addr": "0x142b6f253",
                "name": "loc_142B6F253"
              }
            ]
          },
          {
            "addr": "142b6d3a0",
            "instruction": "test r15, r15"
          },
          {
            "addr": "142b6d3a3",
            "instruction": "mov [rbp+510h+var_98], r8"
          },
          {
            "addr": "142b6d3aa",
            "instruction": "jz loc_142B6D437",
            "refs": [
              {
                "addr": "0x142b6d437",
                "name": "loc_142B6D437"
              }
            ]
          },
          {
            "addr": "142b6d3b0",
            "instruction": "lea rax, ds:0[r15*8]"
          },
          {
            "addr": "142b6d3b8",
            "instruction": "lea r12, [rax+rax*4]"
          },
          {
            "addr": "142b6d3bc",
            "instruction": "cmp r15, 67h ; 'g'"
          },
          {
            "addr": "142b6d3c0",
            "instruction": "jb short loc_142B6D40E",
            "refs": [
              {
                "addr": "0x142b6d40e",
                "name": "loc_142B6D40E"
              }
            ]
          },
          {
            "addr": "142b6d3c2",
            "instruction": "mov rax, 666666666666666h"
          },
          {
            "addr": "142b6d3cc",
            "instruction": "cmp r15, rax"
          },
          {
            "addr": "142b6d3cf",
            "instruction": "jz loc_142B6F259",
            "refs": [
              {
                "addr": "0x142b6f259",
                "name": "loc_142B6F259"
              }
            ]
          },
          {
            "addr": "142b6d3d5",
            "instruction": "add r12, 27h ; '''"
          },
          {
            "addr": "142b6d3d9",
            "instruction": "mov rcx, cs:off_1538E3BF8",
            "refs": [
              {
                "addr": "0x1538e3bf8",
                "name": "off_1538E3BF8"
              }
            ]
          },
          {
            "addr": "142b6d3e0",
            "instruction": "mov rax, [rcx]"
          },
          {
            "addr": "142b6d3e3",
            "instruction": "mov rax, [rax+8]"
          },
          {
            "addr": "142b6d3e7",
            "instruction": "mov rdx, r12",
            "label": "loc_142B6D3E7"
          },
          {
            "addr": "142b6d3ea",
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
            "addr": "142b6d3f0",
            "instruction": "nop"
          },
          {
            "addr": "142b6d3f1",
            "instruction": "mov rdi, rax"
          },
          {
            "addr": "142b6d3f4",
            "instruction": "test rax, rax"
          },
          {
            "addr": "142b6d3f7",
            "instruction": "jz loc_142B6EB93",
            "refs": [
              {
                "addr": "0x142b6eb93",
                "name": "loc_142B6EB93"
              }
            ]
          },
          {
            "addr": "142b6d3fd",
            "instruction": "mov rax, rdi",
            "label": "loc_142B6D3FD"
          },
          {
            "addr": "142b6d400",
            "instruction": "add rdi, 27h ; '''"
          },
          {
            "addr": "142b6d404",
            "instruction": "and rdi, 0FFFFFFFFFFFFFFE0h"
          },
          {
            "addr": "142b6d408",
            "instruction": "mov [rdi-8], rax"
          },
          {
            "addr": "142b6d40c",
            "instruction": "jmp short loc_142B6D439",
            "refs": [
              {
                "addr": "0x142b6d439",
                "name": "loc_142B6D439"
              }
            ]
          },
          {
            "addr": "142b6d40e",
            "instruction": "mov rcx, cs:off_1538E3BF8",
            "label": "loc_142B6D40E",
            "refs": [
              {
                "addr": "0x1538e3bf8",
                "name": "off_1538E3BF8"
              }
            ]
          },
          {
            "addr": "142b6d415",
            "instruction": "mov rax, [rcx]"
          },
          {
            "addr": "142b6d418",
            "instruction": "mov rax, [rax+8]"
          },
          {
            "addr": "142b6d41c",
            "instruction": "mov rdx, r12"
          },
          {
            "addr": "142b6d41f",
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
            "addr": "142b6d425",
            "instruction": "nop"
          },
          {
            "addr": "142b6d426",
            "instruction": "mov rdi, rax"
          },
          {
            "addr": "142b6d429",
            "instruction": "test rax, rax"
          },
          {
            "addr": "142b6d42c",
            "instruction": "jnz short loc_142B6D439",
            "refs": [
              {
                "addr": "0x142b6d439",
                "name": "loc_142B6D439"
              }
            ]
          },
          {
            "addr": "142b6d42e",
            "instruction": "mov rcx, r12"
          },
          {
            "addr": "142b6d431",
            "instruction": "call sub_141320A60",
            "refs": [
              {
                "addr": "0x141320a60",
                "name": "sub_141320A60"
              }
            ]
          },
          {
            "addr": "142b6d436",
            "instruction": "nop"
          },
          {
            "addr": "142b6d437",
            "instruction": "xor edi, edi",
            "label": "loc_142B6D437"
          },
          {
            "addr": "142b6d439",
            "instruction": "movdqa xmm0, [rbp+510h+var_F0]",
            "label": "loc_142B6D439"
          },
          {
            "addr": "142b6d441",
            "instruction": "movdqa xmm1, [rbp+510h+var_E0]"
          },
          {
            "addr": "142b6d449",
            "instruction": "movdqu xmmword ptr [rdi+rsi+10h], xmm1"
          },
          {
            "addr": "142b6d44f",
            "instruction": "movdqu xmmword ptr [rdi+rsi], xmm0"
          },
          {
            "addr": "142b6d454",
            "instruction": "mov qword ptr [rbp+510h+var_E0], 0"
          },
          {
            "addr": "142b6d45f",
            "instruction": "mov qword ptr [rbp+510h+var_E0+8], 0Fh"
          },
          {
            "addr": "142b6d46a",
            "instruction": "mov byte ptr [rbp+510h+var_F0], 0"
          },
          {
            "addr": "142b6d471",
            "instruction": "mov [rdi+rsi+20h], rbx"
          },
          {
            "addr": "142b6d476",
            "instruction": "mov rax, [rbp+510h+var_80]"
          },
          {
            "addr": "142b6d47d",
            "instruction": "mov r12, [rax]"
          },
          {
            "addr": "142b6d480",
            "instruction": "mov rax, [rax+8]"
          },
          {
            "addr": "142b6d484",
            "instruction": "cmp r13, rax"
          },
          {
            "addr": "142b6d487",
            "instruction": "jz loc_142B6D577",
            "refs": [
              {
                "addr": "0x142b6d577",
                "name": "loc_142B6D577"
              }
            ]
          },
          {
            "addr": "142b6d48d",
            "instruction": "cmp r12, r13"
          },
          {
            "addr": "142b6d490",
            "instruction": "mov rbx, [rbp+510h+var_90]"
          },
          {
            "addr": "142b6d497",
            "instruction": "jz short loc_142B6D4FE",
            "refs": [
              {
                "addr": "0x142b6d4fe",
                "name": "loc_142B6D4FE"
              }
            ]
          },
          {
            "addr": "142b6d499",
            "instruction": "xor eax, eax"
          },
          {
            "addr": "142b6d49b",
            "instruction": "nop dword ptr [rax+rax+00h]"
          }
        ],
        "stack_frame": [
          {
            "name": "var_5E8",
            "offset": "0x150",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_580",
            "offset": "0x1b8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "Reserved",
            "offset": "0x1c8",
            "size": "0x8",
            "type": "uintptr_t"
          },
          {
            "name": "var_568",
            "offset": "0x1d0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_560",
            "offset": "0x1d8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_558",
            "offset": "0x1e0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_550",
            "offset": "0x1e8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_548",
            "offset": "0x1f0",
            "size": "0x4",
            "type": "_DWORD"
          },
          {
            "name": "var_540",
            "offset": "0x1f8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_538",
            "offset": "0x200",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_530",
            "offset": "0x208",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_528",
            "offset": "0x210",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_516",
            "offset": "0x222",
            "size": "0x2",
            "type": "_WORD"
          },
          {
            "name": "var_514",
            "offset": "0x224",
            "size": "0x4",
            "type": "_DWORD"
          },
          {
            "name": "var_510",
            "offset": "0x228",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_498",
            "offset": "0x2a0",
            "size": "0x4",
            "type": "_DWORD"
          },
          {
            "name": "var_490",
            "offset": "0x2a8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_488",
            "offset": "0x2b0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_480",
            "offset": "0x2b8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_470",
            "offset": "0x2c8",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_468",
            "offset": "0x2d0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_460",
            "offset": "0x2d8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_458",
            "offset": "0x2e0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_450",
            "offset": "0x2e8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_448",
            "offset": "0x2f0",
            "size": "0x4",
            "type": "_DWORD"
          },
          {
            "name": "var_440",
            "offset": "0x2f8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_438",
            "offset": "0x300",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_430",
            "offset": "0x308",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_428",
            "offset": "0x310",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_420",
            "offset": "0x318",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_418",
            "offset": "0x320",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_410",
            "offset": "0x328",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_400",
            "offset": "0x338",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_3F0",
            "offset": "0x348",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_3E0",
            "offset": "0x358",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_3D0",
            "offset": "0x368",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_3C8",
            "offset": "0x370",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_3C0",
            "offset": "0x378",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_3B8",
            "offset": "0x380",
            "size": "0x18",
            "type": "char[24]"
          },
          {
            "name": "var_3A0",
            "offset": "0x398",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_398",
            "offset": "0x3a0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_390",
            "offset": "0x3a8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_388",
            "offset": "0x3b0",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_380",
            "offset": "0x3b8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_378",
            "offset": "0x3c0",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_368",
            "offset": "0x3d0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_360",
            "offset": "0x3d8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_358",
            "offset": "0x3e0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_350",
            "offset": "0x3e8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_348",
            "offset": "0x3f0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_340",
            "offset": "0x3f8",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_338",
            "offset": "0x400",
            "size": "0x8",
            "type": "char[8]"
          },
          {
            "name": "var_330",
            "offset": "0x408",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_320",
            "offset": "0x418",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_318",
            "offset": "0x420",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_310",
            "offset": "0x428",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_308",
            "offset": "0x430",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_300",
            "offset": "0x438",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2F8",
            "offset": "0x440",
            "size": "0x8",
            "type": "_Mtx_t"
          },
          {
            "name": "var_2F0",
            "offset": "0x448",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_2E0",
            "offset": "0x458",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_2C8",
            "offset": "0x470",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2C0",
            "offset": "0x478",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_2B0",
            "offset": "0x488",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_2A8",
            "offset": "0x490",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2A0",
            "offset": "0x498",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_298",
            "offset": "0x4a0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_290",
            "offset": "0x4a8",
            "size": "0x10",
            "type": "void *[2]"
          },
          {
            "name": "var_280",
            "offset": "0x4b8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_270",
            "offset": "0x4c8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_260",
            "offset": "0x4d8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_250",
            "offset": "0x4e8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_240",
            "offset": "0x4f8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_230",
            "offset": "0x508",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "SRWLock",
            "offset": "0x518",
            "size": "0x10",
            "type": "PSRWLOCK[2]"
          },
          {
            "name": "var_210",
            "offset": "0x528",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_200",
            "offset": "0x538",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_1F0",
            "offset": "0x548",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_1E0",
            "offset": "0x558",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_1D0",
            "offset": "0x568",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_170",
            "offset": "0x5c8",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_168",
            "offset": "0x5d0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_160",
            "offset": "0x5d8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_150",
            "offset": "0x5e8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_140",
            "offset": "0x5f8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_128",
            "offset": "0x610",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_120",
            "offset": "0x618",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_110",
            "offset": "0x628",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_108",
            "offset": "0x630",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_100",
            "offset": "0x638",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_F8",
            "offset": "0x640",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_F0",
            "offset": "0x648",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_E0",
            "offset": "0x658",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_D0",
            "offset": "0x668",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_C0",
            "offset": "0x678",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_B0",
            "offset": "0x688",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_9C",
            "offset": "0x69c",
            "size": "0x4",
            "type": "_DWORD"
          },
          {
            "name": "var_98",
            "offset": "0x6a0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_90",
            "offset": "0x6a8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_84",
            "offset": "0x6b4",
            "size": "0x4",
            "type": "_DWORD"
          },
          {
            "name": "var_80",
            "offset": "0x6b8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_72",
            "offset": "0x6c6",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_71",
            "offset": "0x6c7",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "Src",
            "offset": "0x6c8",
            "size": "0x8",
            "type": "void *"
          },
          {
            "name": "var_61",
            "offset": "0x6d7",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_60",
            "offset": "0x6d8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_50",
            "offset": "0x6e8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "__saved_registers",
            "offset": "0x738",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "__return_address",
            "offset": "0x740",
            "size": "0x8",
            "type": "_UNKNOWN *"
          },
          {
            "name": "arg_8",
            "offset": "0x750",
            "size": "0x8",
            "type": "_QWORD"
          }
        ],
        "return_type": "int",
        "arguments": [
          {
            "name": "arg0",
            "type": "__int64 *"
          },
          {
            "name": "arg1",
            "type": "__m128i *"
          }
        ]
      },
      "instruction_count": 300,
      "total_instructions": null,
      "cursor": {
        "next": 600
      }
    },
    {
      "addr": "0x142B6C910",
      "asm": {
        "name": "sub_142B6C910",
        "start_ea": "0x142b6c910",
        "segment": ".text",
        "lines": [
          {
            "addr": "142b6d4a0",
            "instruction": "movups xmmword ptr [rdi+rax+10h], xmm6",
            "label": "loc_142B6D4A0"
          },
          {
            "addr": "142b6d4a5",
            "instruction": "movups xmmword ptr [rdi+rax], xmm6"
          },
          {
            "addr": "142b6d4a9",
            "instruction": "movdqu xmm0, xmmword ptr [r12+rax]"
          },
          {
            "addr": "142b6d4af",
            "instruction": "movdqu xmm1, xmmword ptr [r12+rax+10h]"
          },
          {
            "addr": "142b6d4b6",
            "instruction": "movdqu xmmword ptr [rdi+rax+10h], xmm1"
          },
          {
            "addr": "142b6d4bc",
            "instruction": "movdqu xmmword ptr [rdi+rax], xmm0"
          },
          {
            "addr": "142b6d4c1",
            "instruction": "mov qword ptr [r12+rax+10h], 0"
          },
          {
            "addr": "142b6d4ca",
            "instruction": "mov qword ptr [r12+rax+18h], 0Fh"
          },
          {
            "addr": "142b6d4d3",
            "instruction": "mov byte ptr [r12+rax], 0"
          },
          {
            "addr": "142b6d4d8",
            "instruction": "mov rcx, [r12+rax+20h]"
          },
          {
            "addr": "142b6d4dd",
            "instruction": "mov [rdi+rax+20h], rcx"
          },
          {
            "addr": "142b6d4e2",
            "instruction": "lea rcx, [r12+rax]"
          },
          {
            "addr": "142b6d4e6",
            "instruction": "add rcx, 28h ; '('"
          },
          {
            "addr": "142b6d4ea",
            "instruction": "add rax, 28h ; '('"
          },
          {
            "addr": "142b6d4ee",
            "instruction": "cmp rcx, r13"
          },
          {
            "addr": "142b6d4f1",
            "instruction": "jnz short loc_142B6D4A0",
            "refs": [
              {
                "addr": "0x142b6d4a0",
                "name": "loc_142B6D4A0"
              }
            ]
          },
          {
            "addr": "142b6d4f3",
            "instruction": "mov rax, [rbp+510h+var_80]"
          },
          {
            "addr": "142b6d4fa",
            "instruction": "mov rax, [rax+8]"
          },
          {
            "addr": "142b6d4fe",
            "instruction": "cmp r13, rax",
            "label": "loc_142B6D4FE"
          },
          {
            "addr": "142b6d501",
            "instruction": "jz loc_142B6D5E3",
            "refs": [
              {
                "addr": "0x142b6d5e3",
                "name": "loc_142B6D5E3"
              }
            ]
          },
          {
            "addr": "142b6d507",
            "instruction": "lea rcx, [rdi+rsi]"
          },
          {
            "addr": "142b6d50b",
            "instruction": "add rcx, 28h ; '('"
          },
          {
            "addr": "142b6d50f",
            "instruction": "xor edx, edx"
          },
          {
            "addr": "142b6d511",
            "instruction": "nop word ptr [rax+rax+00000000h]"
          },
          {
            "addr": "142b6d520",
            "instruction": "movups xmmword ptr [rcx+rdx+10h], xmm6",
            "label": "loc_142B6D520"
          },
          {
            "addr": "142b6d525",
            "instruction": "movups xmmword ptr [rcx+rdx], xmm6"
          },
          {
            "addr": "142b6d529",
            "instruction": "movdqu xmm0, xmmword ptr [r13+rdx+0]"
          },
          {
            "addr": "142b6d530",
            "instruction": "movdqu xmm1, xmmword ptr [r13+rdx+10h]"
          },
          {
            "addr": "142b6d537",
            "instruction": "movdqu xmmword ptr [rcx+rdx+10h], xmm1"
          },
          {
            "addr": "142b6d53d",
            "instruction": "movdqu xmmword ptr [rcx+rdx], xmm0"
          },
          {
            "addr": "142b6d542",
            "instruction": "mov qword ptr [r13+rdx+10h], 0"
          },
          {
            "addr": "142b6d54b",
            "instruction": "mov qword ptr [r13+rdx+18h], 0Fh"
          },
          {
            "addr": "142b6d554",
            "instruction": "mov byte ptr [r13+rdx+0], 0"
          },
          {
            "addr": "142b6d55a",
            "instruction": "mov r8, [r13+rdx+20h]"
          },
          {
            "addr": "142b6d55f",
            "instruction": "mov [rcx+rdx+20h], r8"
          },
          {
            "addr": "142b6d564",
            "instruction": "lea r8, [rdx+r13]"
          },
          {
            "addr": "142b6d568",
            "instruction": "add r8, 28h ; '('"
          },
          {
            "addr": "142b6d56c",
            "instruction": "add rdx, 28h ; '('"
          },
          {
            "addr": "142b6d570",
            "instruction": "cmp r8, rax"
          },
          {
            "addr": "142b6d573",
            "instruction": "jnz short loc_142B6D520",
            "refs": [
              {
                "addr": "0x142b6d520",
                "name": "loc_142B6D520"
              }
            ]
          },
          {
            "addr": "142b6d575",
            "instruction": "jmp short loc_142B6D5E3",
            "refs": [
              {
                "addr": "0x142b6d5e3",
                "name": "loc_142B6D5E3"
              }
            ]
          },
          {
            "addr": "142b6d577",
            "instruction": "cmp r12, r13",
            "label": "loc_142B6D577"
          },
          {
            "addr": "142b6d57a",
            "instruction": "mov rbx, [rbp+510h+var_90]"
          },
          {
            "addr": "142b6d581",
            "instruction": "jz loc_142B6D756",
            "refs": [
              {
                "addr": "0x142b6d756",
                "name": "loc_142B6D756"
              }
            ]
          },
          {
            "addr": "142b6d587",
            "instruction": "xor eax, eax"
          },
          {
            "addr": "142b6d589",
            "instruction": "nop dword ptr [rax+00000000h]"
          },
          {
            "addr": "142b6d590",
            "instruction": "movups xmmword ptr [rdi+rax+10h], xmm6",
            "label": "loc_142B6D590"
          },
          {
            "addr": "142b6d595",
            "instruction": "movups xmmword ptr [rdi+rax], xmm6"
          },
          {
            "addr": "142b6d599",
            "instruction": "movdqu xmm0, xmmword ptr [r12+rax]"
          },
          {
            "addr": "142b6d59f",
            "instruction": "movdqu xmm1, xmmword ptr [r12+rax+10h]"
          },
          {
            "addr": "142b6d5a6",
            "instruction": "movdqu xmmword ptr [rdi+rax+10h], xmm1"
          },
          {
            "addr": "142b6d5ac",
            "instruction": "movdqu xmmword ptr [rdi+rax], xmm0"
          },
          {
            "addr": "142b6d5b1",
            "instruction": "mov qword ptr [r12+rax+10h], 0"
          },
          {
            "addr": "142b6d5ba",
            "instruction": "mov qword ptr [r12+rax+18h], 0Fh"
          },
          {
            "addr": "142b6d5c3",
            "instruction": "mov byte ptr [r12+rax], 0"
          },
          {
            "addr": "142b6d5c8",
            "instruction": "mov rcx, [r12+rax+20h]"
          },
          {
            "addr": "142b6d5cd",
            "instruction": "mov [rdi+rax+20h], rcx"
          },
          {
            "addr": "142b6d5d2",
            "instruction": "lea rcx, [r12+rax]"
          },
          {
            "addr": "142b6d5d6",
            "instruction": "add rcx, 28h ; '('"
          },
          {
            "addr": "142b6d5da",
            "instruction": "add rax, 28h ; '('"
          },
          {
            "addr": "142b6d5de",
            "instruction": "cmp rcx, r13"
          },
          {
            "addr": "142b6d5e1",
            "instruction": "jnz short loc_142B6D590",
            "refs": [
              {
                "addr": "0x142b6d590",
                "name": "loc_142B6D590"
              }
            ]
          },
          {
            "addr": "142b6d5e3",
            "instruction": "mov rcx, [rbp+510h+var_80]",
            "label": "loc_142B6D5E3"
          },
          {
            "addr": "142b6d5ea",
            "instruction": "mov r12, [rcx]"
          },
          {
            "addr": "142b6d5ed",
            "instruction": "test r12, r12",
            "label": "loc_142B6D5ED"
          },
          {
            "addr": "142b6d5f0",
            "instruction": "lea r13, [rbp+510h+var_128]"
          },
          {
            "addr": "142b6d5f7",
            "instruction": "jz loc_142B6D728",
            "refs": [
              {
                "addr": "0x142b6d728",
                "name": "loc_142B6D728"
              }
            ]
          },
          {
            "addr": "142b6d5fd",
            "instruction": "mov rsi, [rcx+8]"
          },
          {
            "addr": "142b6d601",
            "instruction": "cmp r12, rsi"
          },
          {
            "addr": "142b6d604",
            "instruction": "jnz short loc_142B6D635",
            "refs": [
              {
                "addr": "0x142b6d635",
                "name": "loc_142B6D635"
              }
            ]
          },
          {
            "addr": "142b6d606",
            "instruction": "mov rsi, [rbp+510h+var_80]"
          },
          {
            "addr": "142b6d60d",
            "instruction": "jmp short loc_142B6D67C",
            "refs": [
              {
                "addr": "0x142b6d67c",
                "name": "loc_142B6D67C"
              }
            ]
          },
          {
            "addr": "142b6d610",
            "instruction": "call sub_1500BAE10",
            "label": "loc_142B6D610",
            "refs": [
              {
                "addr": "0x1500bae10",
                "name": "sub_1500BAE10"
              }
            ]
          },
          {
            "addr": "142b6d615",
            "instruction": "mov qword ptr [r12+10h], 0",
            "label": "loc_142B6D615"
          },
          {
            "addr": "142b6d61e",
            "instruction": "mov qword ptr [r12+18h], 0Fh"
          },
          {
            "addr": "142b6d627",
            "instruction": "mov byte ptr [r12], 0"
          },
          {
            "addr": "142b6d62c",
            "instruction": "add r12, 28h ; '('"
          },
          {
            "addr": "142b6d630",
            "instruction": "cmp r12, rsi"
          },
          {
            "addr": "142b6d633",
            "instruction": "jz short loc_142B6D672",
            "refs": [
              {
                "addr": "0x142b6d672",
                "name": "loc_142B6D672"
              }
            ]
          },
          {
            "addr": "142b6d635",
            "instruction": "mov rax, [r12+18h]",
            "label": "loc_142B6D635"
          },
          {
            "addr": "142b6d63a",
            "instruction": "cmp rax, 10h"
          },
          {
            "addr": "142b6d63e",
            "instruction": "jb short loc_142B6D615",
            "refs": [
              {
                "addr": "0x142b6d615",
                "name": "loc_142B6D615"
              }
            ]
          },
          {
            "addr": "142b6d640",
            "instruction": "mov rcx, [r12]"
          },
          {
            "addr": "142b6d644",
            "instruction": "lea rdx, [rax+1]"
          },
          {
            "addr": "142b6d648",
            "instruction": "cmp rdx, 1000h"
          },
          {
            "addr": "142b6d64f",
            "instruction": "jb short loc_142B6D610",
            "refs": [
              {
                "addr": "0x142b6d610",
                "name": "loc_142B6D610"
              }
            ]
          },
          {
            "addr": "142b6d651",
            "instruction": "mov r8, [rcx-8]"
          },
          {
            "addr": "142b6d655",
            "instruction": "add rcx, 0FFFFFFFFFFFFFFF8h"
          },
          {
            "addr": "142b6d659",
            "instruction": "sub rcx, r8"
          },
          {
            "addr": "142b6d65c",
            "instruction": "cmp rcx, 20h ; ' '"
          },
          {
            "addr": "142b6d660",
            "instruction": "jnb loc_142B6F239",
            "refs": [
              {
                "addr": "0x142b6f239",
                "name": "loc_142B6F239"
              }
            ]
          },
          {
            "addr": "142b6d666",
            "instruction": "add rax, 28h ; '('"
          },
          {
            "addr": "142b6d66a",
            "instruction": "mov rdx, rax"
          },
          {
            "addr": "142b6d66d",
            "instruction": "mov rcx, r8"
          },
          {
            "addr": "142b6d670",
            "instruction": "jmp short loc_142B6D610",
            "refs": [
              {
                "addr": "0x142b6d610",
                "name": "loc_142B6D610"
              }
            ]
          },
          {
            "addr": "142b6d672",
            "instruction": "mov rsi, [rbp+510h+var_80]",
            "label": "loc_142B6D672"
          },
          {
            "addr": "142b6d679",
            "instruction": "mov r12, [rsi]"
          },
          {
            "addr": "142b6d67c",
            "instruction": "mov rdx, [rsi+10h]",
            "label": "loc_142B6D67C"
          },
          {
            "addr": "142b6d680",
            "instruction": "sub rdx, r12"
          },
          {
            "addr": "142b6d683",
            "instruction": "cmp rdx, 1000h"
          },
          {
            "addr": "142b6d68a",
            "instruction": "jb short loc_142B6D6A9",
            "refs": [
              {
                "addr": "0x142b6d6a9",
                "name": "loc_142B6D6A9"
              }
            ]
          },
          {
            "addr": "142b6d68c",
            "instruction": "mov rax, [r12-8]"
          },
          {
            "addr": "142b6d691",
            "instruction": "add r12, 0FFFFFFFFFFFFFFF8h"
          },
          {
            "addr": "142b6d695",
            "instruction": "sub r12, rax"
          },
          {
            "addr": "142b6d698",
            "instruction": "cmp r12, 20h ; ' '"
          },
          {
            "addr": "142b6d69c",
            "instruction": "jnb loc_142B6F239",
            "refs": [
              {
                "addr": "0x142b6f239",
                "name": "loc_142B6F239"
              }
            ]
          },
          {
            "addr": "142b6d6a2",
            "instruction": "add rdx, 27h ; '''"
          },
          {
            "addr": "142b6d6a6",
            "instruction": "mov r12, rax"
          },
          {
            "addr": "142b6d6a9",
            "instruction": "mov rcx, r12",
            "label": "loc_142B6D6A9"
          },
          {
            "addr": "142b6d6ac",
            "instruction": "call sub_1500BAE10",
            "refs": [
              {
                "addr": "0x1500bae10",
                "name": "sub_1500BAE10"
              }
            ]
          },
          {
            "addr": "142b6d6b1",
            "instruction": "mov rax, qword ptr [rbp+510h+var_E0+8]"
          },
          {
            "addr": "142b6d6b8",
            "instruction": "mov [rsi], rdi"
          },
          {
            "addr": "142b6d6bb",
            "instruction": "mov rcx, [rbp+510h+var_98]"
          },
          {
            "addr": "142b6d6c2",
            "instruction": "lea rcx, [rcx+rcx*4]"
          },
          {
            "addr": "142b6d6c6",
            "instruction": "lea rcx, [rdi+rcx*8]"
          },
          {
            "addr": "142b6d6ca",
            "instruction": "mov [rsi+8], rcx"
          },
          {
            "addr": "142b6d6ce",
            "instruction": "lea rcx, [r15+r15*4]"
          },
          {
            "addr": "142b6d6d2",
            "instruction": "lea rcx, [rdi+rcx*8]"
          },
          {
            "addr": "142b6d6d6",
            "instruction": "mov [rsi+10h], rcx"
          },
          {
            "addr": "142b6d6da",
            "instruction": "cmp rax, 10h"
          },
          {
            "addr": "142b6d6de",
            "instruction": "mov r15, [rbp+510h+var_108]"
          },
          {
            "addr": "142b6d6e5",
            "instruction": "jb loc_142B6D2E1",
            "refs": [
              {
                "addr": "0x142b6d2e1",
                "name": "loc_142B6D2E1"
              }
            ]
          },
          {
            "addr": "142b6d6eb",
            "instruction": "mov rcx, qword ptr [rbp+510h+var_F0]"
          },
          {
            "addr": "142b6d6f2",
            "instruction": "lea rdx, [rax+1]"
          },
          {
            "addr": "142b6d6f6",
            "instruction": "cmp rdx, 1000h"
          },
          {
            "addr": "142b6d6fd",
            "instruction": "jb short loc_142B6D71E",
            "refs": [
              {
                "addr": "0x142b6d71e",
                "name": "loc_142B6D71E"
              }
            ]
          },
          {
            "addr": "142b6d6ff",
            "instruction": "mov r8, [rcx-8]"
          },
          {
            "addr": "142b6d703",
            "instruction": "add rcx, 0FFFFFFFFFFFFFFF8h"
          },
          {
            "addr": "142b6d707",
            "instruction": "sub rcx, r8"
          },
          {
            "addr": "142b6d70a",
            "instruction": "cmp rcx, 20h ; ' '"
          },
          {
            "addr": "142b6d70e",
            "instruction": "jnb loc_142B6F239",
            "refs": [
              {
                "addr": "0x142b6f239",
                "name": "loc_142B6F239"
              }
            ]
          },
          {
            "addr": "142b6d714",
            "instruction": "add rax, 28h ; '('"
          },
          {
            "addr": "142b6d718",
            "instruction": "mov rdx, rax"
          },
          {
            "addr": "142b6d71b",
            "instruction": "mov rcx, r8"
          },
          {
            "addr": "142b6d71e",
            "instruction": "call sub_1500BAE10",
            "label": "loc_142B6D71E",
            "refs": [
              {
                "addr": "0x1500bae10",
                "name": "sub_1500BAE10"
              }
            ]
          },
          {
            "addr": "142b6d723",
            "instruction": "jmp loc_142B6D2E1",
            "refs": [
              {
                "addr": "0x142b6d2e1",
                "name": "loc_142B6D2E1"
              }
            ]
          },
          {
            "addr": "142b6d728",
            "instruction": "mov [rcx], rdi",
            "label": "loc_142B6D728"
          },
          {
            "addr": "142b6d72b",
            "instruction": "mov rax, [rbp+510h+var_98]"
          },
          {
            "addr": "142b6d732",
            "instruction": "lea rax, [rax+rax*4]"
          },
          {
            "addr": "142b6d736",
            "instruction": "lea rax, [rdi+rax*8]"
          },
          {
            "addr": "142b6d73a",
            "instruction": "mov [rcx+8], rax"
          },
          {
            "addr": "142b6d73e",
            "instruction": "lea rax, [r15+r15*4]"
          },
          {
            "addr": "142b6d742",
            "instruction": "lea rax, [rdi+rax*8]"
          },
          {
            "addr": "142b6d746",
            "instruction": "mov [rcx+10h], rax"
          },
          {
            "addr": "142b6d74a",
            "instruction": "mov r15, [rbp+510h+var_108]"
          },
          {
            "addr": "142b6d751",
            "instruction": "jmp loc_142B6D2E1",
            "refs": [
              {
                "addr": "0x142b6d2e1",
                "name": "loc_142B6D2E1"
              }
            ]
          },
          {
            "addr": "142b6d756",
            "instruction": "mov rcx, [rbp+510h+var_80]",
            "label": "loc_142B6D756"
          },
          {
            "addr": "142b6d75d",
            "instruction": "jmp loc_142B6D5ED",
            "refs": [
              {
                "addr": "0x142b6d5ed",
                "name": "loc_142B6D5ED"
              }
            ]
          },
          {
            "addr": "142b6d762",
            "instruction": "mov rdi, [r15+160h]",
            "label": "loc_142B6D762"
          },
          {
            "addr": "142b6d769",
            "instruction": "jmp short loc_142B6D773",
            "refs": [
              {
                "addr": "0x142b6d773",
                "name": "loc_142B6D773"
              }
            ]
          },
          {
            "addr": "142b6d76b",
            "instruction": "test ecx, ecx",
            "label": "loc_142B6D76B"
          },
          {
            "addr": "142b6d76d",
            "instruction": "jnz loc_142B6ED35",
            "refs": [
              {
                "addr": "0x142b6ed35",
                "name": "loc_142B6ED35"
              }
            ]
          },
          {
            "addr": "142b6d773",
            "instruction": "cmp qword ptr [r15+168h], 10h",
            "label": "loc_142B6D773"
          },
          {
            "addr": "142b6d77b",
            "instruction": "mov rax, rbx"
          },
          {
            "addr": "142b6d77e",
            "instruction": "jb short loc_142B6D787",
            "refs": [
              {
                "addr": "0x142b6d787",
                "name": "loc_142B6D787"
              }
            ]
          },
          {
            "addr": "142b6d780",
            "instruction": "mov rax, [r15+150h]"
          },
          {
            "addr": "142b6d787",
            "instruction": "lea rcx, off_150286938",
            "label": "loc_142B6D787",
            "refs": [
              {
                "addr": "0x150286938",
                "name": "off_150286938"
              }
            ]
          },
          {
            "addr": "142b6d78e",
            "instruction": "mov [rbp+510h+var_380], rcx"
          },
          {
            "addr": "142b6d795",
            "instruction": "lea rcx, [rbp+510h+var_378]"
          },
          {
            "addr": "142b6d79c",
            "instruction": "movups xmmword ptr [rcx], xmm6"
          },
          {
            "addr": "142b6d79f",
            "instruction": "mov qword ptr [rcx+10h], 0"
          },
          {
            "addr": "142b6d7a7",
            "instruction": "mov [rbp+510h+var_360], 0Fh"
          },
          {
            "addr": "142b6d7b2",
            "instruction": "mov [rbp+510h+var_358], rax"
          },
          {
            "addr": "142b6d7b9",
            "instruction": "mov [rbp+510h+var_350], rdi"
          },
          {
            "addr": "142b6d7c0",
            "instruction": "mov [rbp+510h+var_348], 0"
          },
          {
            "addr": "142b6d7cb",
            "instruction": "mov [rbp+510h+var_340], 0"
          },
          {
            "addr": "142b6d7d2",
            "instruction": "lea rcx, [rbp+510h+var_380]",
            "label": "loc_142B6D7D2"
          },
          {
            "addr": "142b6d7d9",
            "instruction": "lea r14, [rbp+510h+SRWLock]"
          },
          {
            "addr": "142b6d7e0",
            "instruction": "mov rdx, r14"
          },
          {
            "addr": "142b6d7e3",
            "instruction": "call sub_141112350",
            "refs": [
              {
                "addr": "0x141112350",
                "name": "sub_141112350"
              }
            ]
          },
          {
            "addr": "142b6d7e8",
            "instruction": "nop"
          },
          {
            "addr": "142b6d7e9",
            "instruction": "mov rax, 0ED1AFA7A94A41F64h",
            "label": "loc_142B6D7E9"
          },
          {
            "addr": "142b6d7f3",
            "instruction": "mov qword ptr [rbp+510h+var_F0], rax"
          },
          {
            "addr": "142b6d7fa",
            "instruction": "lea rax, asc_150B8482D+0Fh; \"-\""
          },
          {
            "addr": "142b6d801",
            "instruction": "mov qword ptr [rbp+510h+var_F0+8], rax"
          },
          {
            "addr": "142b6d808",
            "instruction": "mov qword ptr [rbp+510h+var_E0], 1"
          },
          {
            "addr": "142b6d813",
            "instruction": "mov dword ptr [rbp+510h+var_E0+8], 143h"
          },
          {
            "addr": "142b6d81d",
            "instruction": "lea rax, sub_1408E3B90",
            "refs": [
              {
                "addr": "0x1408e3b90",
                "name": "sub_1408E3B90"
              }
            ]
          },
          {
            "addr": "142b6d824",
            "instruction": "mov qword ptr [rbp+510h+var_150], rax"
          },
          {
            "addr": "142b6d82b",
            "instruction": "lea rax, sub_140CE7750",
            "refs": [
              {
                "addr": "0x140ce7750",
                "name": "sub_140CE7750"
              }
            ]
          },
          {
            "addr": "142b6d832",
            "instruction": "mov qword ptr [rbp+510h+var_150+8], rax"
          },
          {
            "addr": "142b6d839",
            "instruction": "lea rax, [rbp+510h+var_F0]"
          },
          {
            "addr": "142b6d840",
            "instruction": "mov [rsp+590h+Reserved], rax"
          },
          {
            "addr": "142b6d845",
            "instruction": "mov rcx, r14"
          },
          {
            "addr": "142b6d848",
            "instruction": "mov edx, 8"
          },
          {
            "addr": "142b6d84d",
            "instruction": "mov r8d, 6"
          },
          {
            "addr": "142b6d853",
            "instruction": "lea r9, [rbp+510h+var_150]"
          },
          {
            "addr": "142b6d85a",
            "instruction": "call sub_140CE7680",
            "refs": [
              {
                "addr": "0x140ce7680",
                "name": "sub_140CE7680"
              }
            ]
          },
          {
            "addr": "142b6d85f",
            "instruction": "xor ebx, ebx"
          },
          {
            "addr": "142b6d861",
            "instruction": "cmp byte ptr [rax+40h], 0"
          },
          {
            "addr": "142b6d865",
            "instruction": "jz short loc_142B6D869",
            "refs": [
              {
                "addr": "0x142b6d869",
                "name": "loc_142B6D869"
              }
            ]
          },
          {
            "addr": "142b6d867",
            "instruction": "mov ebx, [rax]"
          },
          {
            "addr": "142b6d869",
            "instruction": "cmp [rbp+510h+var_1E0], 0",
            "label": "loc_142B6D869"
          },
          {
            "addr": "142b6d870",
            "instruction": "jnz loc_142B6D910",
            "refs": [
              {
                "addr": "0x142b6d910",
                "name": "loc_142B6D910"
              }
            ]
          },
          {
            "addr": "142b6d876",
            "instruction": "mov r14, qword ptr [rbp+510h+var_200+8]"
          },
          {
            "addr": "142b6d87d",
            "instruction": "test r14, r14"
          },
          {
            "addr": "142b6d880",
            "instruction": "jz loc_142B6D904",
            "refs": [
              {
                "addr": "0x142b6d904",
                "name": "loc_142B6D904"
              }
            ]
          },
          {
            "addr": "142b6d886",
            "instruction": "mov rsi, qword ptr [rbp+510h+var_1F0]"
          },
          {
            "addr": "142b6d88d",
            "instruction": "cmp r14, rsi"
          },
          {
            "addr": "142b6d890",
            "instruction": "jz short loc_142B6D8BB",
            "refs": [
              {
                "addr": "0x142b6d8bb",
                "name": "loc_142B6D8BB"
              }
            ]
          },
          {
            "addr": "142b6d892",
            "instruction": "lea r13, [rbp+510h+var_200+8]"
          },
          {
            "addr": "142b6d899",
            "instruction": "nop dword ptr [rax+00000000h]"
          },
          {
            "addr": "142b6d8a0",
            "instruction": "mov rcx, r13",
            "label": "loc_142B6D8A0"
          },
          {
            "addr": "142b6d8a3",
            "instruction": "mov rdx, r14"
          },
          {
            "addr": "142b6d8a6",
            "instruction": "call sub_1408D8380",
            "refs": [
              {
                "addr": "0x1408d8380",
                "name": "sub_1408D8380"
              }
            ]
          },
          {
            "addr": "142b6d8ab",
            "instruction": "add r14, 40h ; '@'"
          },
          {
            "addr": "142b6d8af",
            "instruction": "cmp r14, rsi"
          },
          {
            "addr": "142b6d8b2",
            "instruction": "jnz short loc_142B6D8A0",
            "refs": [
              {
                "addr": "0x142b6d8a0",
                "name": "loc_142B6D8A0"
              }
            ]
          },
          {
            "addr": "142b6d8b4",
            "instruction": "mov r14, qword ptr [rbp+510h+var_200+8]"
          },
          {
            "addr": "142b6d8bb",
            "instruction": "mov rdx, qword ptr [rbp+510h+var_1F0+8]",
            "label": "loc_142B6D8BB"
          },
          {
            "addr": "142b6d8c2",
            "instruction": "sub rdx, r14"
          },
          {
            "addr": "142b6d8c5",
            "instruction": "cmp rdx, 1000h"
          },
          {
            "addr": "142b6d8cc",
            "instruction": "jb short loc_142B6D8EA",
            "refs": [
              {
                "addr": "0x142b6d8ea",
                "name": "loc_142B6D8EA"
              }
            ]
          },
          {
            "addr": "142b6d8ce",
            "instruction": "mov rax, [r14-8]"
          },
          {
            "addr": "142b6d8d2",
            "instruction": "add r14, 0FFFFFFFFFFFFFFF8h"
          },
          {
            "addr": "142b6d8d6",
            "instruction": "sub r14, rax"
          },
          {
            "addr": "142b6d8d9",
            "instruction": "cmp r14, 20h ; ' '"
          },
          {
            "addr": "142b6d8dd",
            "instruction": "jnb loc_142B6F239",
            "refs": [
              {
                "addr": "0x142b6f239",
                "name": "loc_142B6F239"
              }
            ]
          },
          {
            "addr": "142b6d8e3",
            "instruction": "or rdx, 27h"
          },
          {
            "addr": "142b6d8e7",
            "instruction": "mov r14, rax"
          },
          {
            "addr": "142b6d8ea",
            "instruction": "mov rcx, r14",
            "label": "loc_142B6D8EA"
          },
          {
            "addr": "142b6d8ed",
            "instruction": "call sub_1500BAE10",
            "refs": [
              {
                "addr": "0x1500bae10",
                "name": "sub_1500BAE10"
              }
            ]
          },
          {
            "addr": "142b6d8f2",
            "instruction": "lea rax, [rbp+510h+var_200+8]"
          },
          {
            "addr": "142b6d8f9",
            "instruction": "movups xmmword ptr [rax], xmm6"
          },
          {
            "addr": "142b6d8fc",
            "instruction": "mov qword ptr [rax+10h], 0"
          },
          {
            "addr": "142b6d904",
            "instruction": "lea rcx, [rbp+510h+var_210]",
            "label": "loc_142B6D904"
          },
          {
            "addr": "142b6d90b",
            "instruction": "call sub_1408D8440",
            "refs": [
              {
                "addr": "0x1408d8440",
                "name": "sub_1408D8440"
              }
            ]
          },
          {
            "addr": "142b6d910",
            "instruction": "mov ecx, ebx",
            "label": "loc_142B6D910"
          },
          {
            "addr": "142b6d912",
            "instruction": "shr ecx, 0Ah"
          },
          {
            "addr": "142b6d915",
            "instruction": "and cl, 3"
          },
          {
            "addr": "142b6d918",
            "instruction": "mov eax, ebx"
          },
          {
            "addr": "142b6d91a",
            "instruction": "shr eax, 7"
          },
          {
            "addr": "142b6d91d",
            "instruction": "and eax, 18h"
          },
          {
            "addr": "142b6d920",
            "instruction": "mov rax, [r15+rax+1E0h]"
          },
          {
            "addr": "142b6d928",
            "instruction": "test rax, rax"
          },
          {
            "addr": "142b6d92b",
            "instruction": "jz loc_142B6D9E3",
            "refs": [
              {
                "addr": "0x142b6d9e3",
                "name": "loc_142B6D9E3"
              }
            ]
          },
          {
            "addr": "142b6d931",
            "instruction": "mov [rbp+510h+var_9C], ecx"
          },
          {
            "addr": "142b6d937",
            "instruction": "mov r12d, ebx"
          },
          {
            "addr": "142b6d93a",
            "instruction": "and r12d, 3FFh"
          },
          {
            "addr": "142b6d941",
            "instruction": "shr ebx, 0Ch"
          },
          {
            "addr": "142b6d944",
            "instruction": "and bl, 3"
          },
          {
            "addr": "142b6d947",
            "instruction": "mov r13, [rax]"
          },
          {
            "addr": "142b6d94a",
            "instruction": "mov r8d, 0B0h; Size",
            "comments": [
              "Size"
            ]
          },
          {
            "addr": "142b6d950",
            "instruction": "lea r14, [rbp+510h+SRWLock]"
          },
          {
            "addr": "142b6d957",
            "instruction": "mov rcx, r14; void *",
            "comments": [
              "void *"
            ]
          },
          {
            "addr": "142b6d95a",
            "instruction": "mov rdx, [rbp+510h+Src]; Src",
            "comments": [
              "Src"
            ]
          },
          {
            "addr": "142b6d961",
            "instruction": "call memcpy",
            "refs": [
              {
                "addr": "0x1500cbf30",
                "name": "memcpy"
              }
            ]
          },
          {
            "addr": "142b6d966",
            "instruction": "mov [rbp+510h+var_84], ebx"
          },
          {
            "addr": "142b6d96c",
            "instruction": "mov [rbp+510h+var_170], bl"
          },
          {
            "addr": "142b6d972",
            "instruction": "mov rax, [r13+0]"
          },
          {
            "addr": "142b6d976",
            "instruction": "mov rax, [rax+48h]"
          },
          {
            "addr": "142b6d97a",
            "instruction": "mov [rbp+510h+var_98], r13",
            "label": "loc_142B6D97A"
          },
          {
            "addr": "142b6d981",
            "instruction": "mov rcx, r13"
          },
          {
            "addr": "142b6d984",
            "instruction": "lea rsi, [rbp+510h+var_2C8]"
          },
          {
            "addr": "142b6d98b",
            "instruction": "mov rdx, r14"
          },
          {
            "addr": "142b6d98e",
            "instruction": "mov dword ptr [rbp+510h+var_80], r12d"
          },
          {
            "addr": "142b6d995",
            "instruction": "mov r8d, r12d"
          },
          {
            "addr": "142b6d998",
            "instruction": "mov r9, rdi"
          },
          {
            "addr": "142b6d99b",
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
            "addr": "142b6d9a1",
            "instruction": "nop"
          },
          {
            "addr": "142b6d9a2",
            "instruction": "lea r14, [rbp+510h+var_200+8]"
          },
          {
            "addr": "142b6d9a9",
            "instruction": "mov rbx, [rbp+510h+var_90]"
          },
          {
            "addr": "142b6d9b0",
            "instruction": "test eax, eax"
          },
          {
            "addr": "142b6d9b2",
            "instruction": "jz short loc_142B6DA0E",
            "refs": [
              {
                "addr": "0x142b6da0e",
                "name": "loc_142B6DA0E"
              }
            ]
          },
          {
            "addr": "142b6d9b4",
            "instruction": "cmp eax, 2"
          },
          {
            "addr": "142b6d9b7",
            "instruction": "jnz loc_142B6DA6C",
            "refs": [
              {
                "addr": "0x142b6da6c",
                "name": "loc_142B6DA6C"
              }
            ]
          },
          {
            "addr": "142b6d9bd",
            "instruction": "mov rcx, r15"
          },
          {
            "addr": "142b6d9c0",
            "instruction": "mov rdi, [rbp+510h+Src]"
          },
          {
            "addr": "142b6d9c7",
            "instruction": "mov rdx, rdi"
          },
          {
            "addr": "142b6d9ca",
            "instruction": "mov r8d, 29h ; ')'"
          },
          {
            "addr": "142b6d9d0",
            "instruction": "call sub_142B6FC90",
            "refs": [
              {
                "addr": "0x142b6fc90",
                "name": "sub_142B6FC90"
              }
            ]
          },
          {
            "addr": "142b6d9d5",
            "instruction": "xor esi, esi"
          },
          {
            "addr": "142b6d9d7",
            "instruction": "lea r13, [rbp+510h+var_128]"
          },
          {
            "addr": "142b6d9de",
            "instruction": "jmp loc_142B6EB32",
            "refs": [
              {
                "addr": "0x142b6eb32",
                "name": "loc_142B6EB32"
              }
            ]
          },
          {
            "addr": "142b6d9e3",
            "instruction": "test cl, cl",
            "label": "loc_142B6D9E3"
          },
          {
            "addr": "142b6d9e5",
            "instruction": "lea r14, [rbp+510h+var_200+8]"
          },
          {
            "addr": "142b6d9ec",
            "instruction": "jz loc_142B6DA7A",
            "refs": [
              {
                "addr": "0x142b6da7a",
                "name": "loc_142B6DA7A"
              }
            ]
          },
          {
            "addr": "142b6d9f2",
            "instruction": "xor esi, esi"
          },
          {
            "addr": "142b6d9f4",
            "instruction": "lea r13, [rbp+510h+var_128]"
          },
          {
            "addr": "142b6d9fb",
            "instruction": "mov rdi, [rbp+510h+Src]"
          },
          {
            "addr": "142b6da02",
            "instruction": "mov rbx, [rbp+510h+var_90]"
          },
          {
            "addr": "142b6da09",
            "instruction": "jmp loc_142B6EB32",
            "refs": [
              {
                "addr": "0x142b6eb32",
                "name": "loc_142B6EB32"
              }
            ]
          },
          {
            "addr": "142b6da0e",
            "instruction": "mov r12, [rbp+510h+var_348]",
            "label": "loc_142B6DA0E"
          },
          {
            "addr": "142b6da15",
            "instruction": "lea rcx, [rbp+510h+var_100]"
          },
          {
            "addr": "142b6da1c",
            "instruction": "mov edx, dword ptr [rbp+510h+var_80]"
          },
          {
            "addr": "142b6da22",
            "instruction": "call sub_142B65520",
            "refs": [
              {
                "addr": "0x142b65520",
                "name": "sub_142B65520"
              }
            ]
          },
          {
            "addr": "142b6da27",
            "instruction": "nop"
          },
          {
            "addr": "142b6da28",
            "instruction": "cmp [rbp+510h+var_100], 0"
          },
          {
            "addr": "142b6da30",
            "instruction": "jz short loc_142B6DAA7",
            "refs": [
              {
                "addr": "0x142b6daa7",
                "name": "loc_142B6DAA7"
              }
            ]
          },
          {
            "addr": "142b6da32",
            "instruction": "mov [rbp+510h+var_308], r12"
          },
          {
            "addr": "142b6da39",
            "instruction": "call _Query_perf_frequency",
            "refs": [
              {
                "addr": "0x1500ca9b0",
                "name": "_Query_perf_frequency"
              }
            ]
          },
          {
            "addr": "142b6da3e",
            "instruction": "mov r14, rax"
          },
          {
            "addr": "142b6da41",
            "instruction": "call _Query_perf_counter",
            "refs": [
              {
                "addr": "0x1500ca9c0",
                "name": "_Query_perf_counter"
              }
            ]
          },
          {
            "addr": "142b6da46",
            "instruction": "cmp r14, 16E3600h"
          },
          {
            "addr": "142b6da4d",
            "instruction": "jz short loc_142B6DAB6",
            "refs": [
              {
                "addr": "0x142b6dab6",
                "name": "loc_142B6DAB6"
              }
            ]
          },
          {
            "addr": "142b6da4f",
            "instruction": "cmp r14, 989680h"
          },
          {
            "addr": "142b6da56",
            "instruction": "mov r12d, [rbp+510h+var_84]"
          },
          {
            "addr": "142b6da5d",
            "instruction": "jnz loc_142B6DB15",
            "refs": [
              {
                "addr": "0x142b6db15",
                "name": "loc_142B6DB15"
              }
            ]
          },
          {
            "addr": "142b6da63",
            "instruction": "imul rdx, rax, 64h ; 'd'"
          },
          {
            "addr": "142b6da67",
            "instruction": "jmp loc_142B6DB5B",
            "refs": [
              {
                "addr": "0x142b6db5b",
                "name": "loc_142B6DB5B"
              }
            ]
          }
        ],
        "stack_frame": [
          {
            "name": "var_5E8",
            "offset": "0x150",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_580",
            "offset": "0x1b8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "Reserved",
            "offset": "0x1c8",
            "size": "0x8",
            "type": "uintptr_t"
          },
          {
            "name": "var_568",
            "offset": "0x1d0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_560",
            "offset": "0x1d8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_558",
            "offset": "0x1e0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_550",
            "offset": "0x1e8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_548",
            "offset": "0x1f0",
            "size": "0x4",
            "type": "_DWORD"
          },
          {
            "name": "var_540",
            "offset": "0x1f8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_538",
            "offset": "0x200",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_530",
            "offset": "0x208",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_528",
            "offset": "0x210",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_516",
            "offset": "0x222",
            "size": "0x2",
            "type": "_WORD"
          },
          {
            "name": "var_514",
            "offset": "0x224",
            "size": "0x4",
            "type": "_DWORD"
          },
          {
            "name": "var_510",
            "offset": "0x228",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_498",
            "offset": "0x2a0",
            "size": "0x4",
            "type": "_DWORD"
          },
          {
            "name": "var_490",
            "offset": "0x2a8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_488",
            "offset": "0x2b0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_480",
            "offset": "0x2b8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_470",
            "offset": "0x2c8",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_468",
            "offset": "0x2d0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_460",
            "offset": "0x2d8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_458",
            "offset": "0x2e0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_450",
            "offset": "0x2e8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_448",
            "offset": "0x2f0",
            "size": "0x4",
            "type": "_DWORD"
          },
          {
            "name": "var_440",
            "offset": "0x2f8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_438",
            "offset": "0x300",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_430",
            "offset": "0x308",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_428",
            "offset": "0x310",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_420",
            "offset": "0x318",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_418",
            "offset": "0x320",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_410",
            "offset": "0x328",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_400",
            "offset": "0x338",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_3F0",
            "offset": "0x348",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_3E0",
            "offset": "0x358",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_3D0",
            "offset": "0x368",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_3C8",
            "offset": "0x370",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_3C0",
            "offset": "0x378",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_3B8",
            "offset": "0x380",
            "size": "0x18",
            "type": "char[24]"
          },
          {
            "name": "var_3A0",
            "offset": "0x398",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_398",
            "offset": "0x3a0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_390",
            "offset": "0x3a8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_388",
            "offset": "0x3b0",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_380",
            "offset": "0x3b8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_378",
            "offset": "0x3c0",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_368",
            "offset": "0x3d0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_360",
            "offset": "0x3d8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_358",
            "offset": "0x3e0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_350",
            "offset": "0x3e8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_348",
            "offset": "0x3f0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_340",
            "offset": "0x3f8",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_338",
            "offset": "0x400",
            "size": "0x8",
            "type": "char[8]"
          },
          {
            "name": "var_330",
            "offset": "0x408",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_320",
            "offset": "0x418",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_318",
            "offset": "0x420",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_310",
            "offset": "0x428",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_308",
            "offset": "0x430",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_300",
            "offset": "0x438",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2F8",
            "offset": "0x440",
            "size": "0x8",
            "type": "_Mtx_t"
          },
          {
            "name": "var_2F0",
            "offset": "0x448",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_2E0",
            "offset": "0x458",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_2C8",
            "offset": "0x470",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2C0",
            "offset": "0x478",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_2B0",
            "offset": "0x488",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_2A8",
            "offset": "0x490",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2A0",
            "offset": "0x498",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_298",
            "offset": "0x4a0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_290",
            "offset": "0x4a8",
            "size": "0x10",
            "type": "void *[2]"
          },
          {
            "name": "var_280",
            "offset": "0x4b8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_270",
            "offset": "0x4c8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_260",
            "offset": "0x4d8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_250",
            "offset": "0x4e8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_240",
            "offset": "0x4f8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_230",
            "offset": "0x508",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "SRWLock",
            "offset": "0x518",
            "size": "0x10",
            "type": "PSRWLOCK[2]"
          },
          {
            "name": "var_210",
            "offset": "0x528",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_200",
            "offset": "0x538",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_1F0",
            "offset": "0x548",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_1E0",
            "offset": "0x558",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_1D0",
            "offset": "0x568",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_170",
            "offset": "0x5c8",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_168",
            "offset": "0x5d0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_160",
            "offset": "0x5d8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_150",
            "offset": "0x5e8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_140",
            "offset": "0x5f8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_128",
            "offset": "0x610",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_120",
            "offset": "0x618",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_110",
            "offset": "0x628",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_108",
            "offset": "0x630",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_100",
            "offset": "0x638",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_F8",
            "offset": "0x640",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_F0",
            "offset": "0x648",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_E0",
            "offset": "0x658",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_D0",
            "offset": "0x668",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_C0",
            "offset": "0x678",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_B0",
            "offset": "0x688",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_9C",
            "offset": "0x69c",
            "size": "0x4",
            "type": "_DWORD"
          },
          {
            "name": "var_98",
            "offset": "0x6a0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_90",
            "offset": "0x6a8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_84",
            "offset": "0x6b4",
            "size": "0x4",
            "type": "_DWORD"
          },
          {
            "name": "var_80",
            "offset": "0x6b8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_72",
            "offset": "0x6c6",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_71",
            "offset": "0x6c7",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "Src",
            "offset": "0x6c8",
            "size": "0x8",
            "type": "void *"
          },
          {
            "name": "var_61",
            "offset": "0x6d7",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_60",
            "offset": "0x6d8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_50",
            "offset": "0x6e8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "__saved_registers",
            "offset": "0x738",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "__return_address",
            "offset": "0x740",
            "size": "0x8",
            "type": "_UNKNOWN *"
          },
          {
            "name": "arg_8",
            "offset": "0x750",
            "size": "0x8",
            "type": "_QWORD"
          }
        ],
        "return_type": "int",
        "arguments": [
          {
            "name": "arg0",
            "type": "__int64 *"
          },
          {
            "name": "arg1",
            "type": "__m128i *"
          }
        ]
      },
      "instruction_count": 300,
      "total_instructions": null,
      "cursor": {
        "next": 900
      }
    },
    {
      "addr": "0x142B6C910",
      "asm": {
        "name": "sub_142B6C910",
        "start_ea": "0x142b6c910",
        "segment": ".text",
        "lines": [
          {
            "addr": "142b6da6c",
            "instruction": "xor esi, esi",
            "label": "loc_142B6DA6C"
          },
          {
            "addr": "142b6da6e",
            "instruction": "lea r13, [rbp+510h+var_128]"
          },
          {
            "addr": "142b6da75",
            "instruction": "jmp loc_142B6EB2B",
            "refs": [
              {
                "addr": "0x142b6eb2b",
                "name": "loc_142B6EB2B"
              }
            ]
          },
          {
            "addr": "142b6da7a",
            "instruction": "mov rcx, r15",
            "label": "loc_142B6DA7A"
          },
          {
            "addr": "142b6da7d",
            "instruction": "mov rdi, [rbp+510h+Src]"
          },
          {
            "addr": "142b6da84",
            "instruction": "mov rdx, rdi"
          },
          {
            "addr": "142b6da87",
            "instruction": "mov r8d, 29h ; ')'"
          },
          {
            "addr": "142b6da8d",
            "instruction": "call sub_142B6FC90",
            "refs": [
              {
                "addr": "0x142b6fc90",
                "name": "sub_142B6FC90"
              }
            ]
          },
          {
            "addr": "142b6da92",
            "instruction": "xor esi, esi"
          },
          {
            "addr": "142b6da94",
            "instruction": "lea r13, [rbp+510h+var_128]"
          },
          {
            "addr": "142b6da9b",
            "instruction": "mov rbx, [rbp+510h+var_90]"
          },
          {
            "addr": "142b6daa2",
            "instruction": "jmp loc_142B6EB32",
            "refs": [
              {
                "addr": "0x142b6eb32",
                "name": "loc_142B6EB32"
              }
            ]
          },
          {
            "addr": "142b6daa7",
            "instruction": "mov sil, 1",
            "label": "loc_142B6DAA7"
          },
          {
            "addr": "142b6daaa",
            "instruction": "lea r13, [rbp+510h+var_128]"
          },
          {
            "addr": "142b6dab1",
            "instruction": "jmp loc_142B6EAF4",
            "refs": [
              {
                "addr": "0x142b6eaf4",
                "name": "loc_142B6EAF4"
              }
            ]
          },
          {
            "addr": "142b6dab6",
            "instruction": "mov rcx, rax",
            "label": "loc_142B6DAB6"
          },
          {
            "addr": "142b6dab9",
            "instruction": "mov r9, 0B2F4FC0794908CF3h"
          },
          {
            "addr": "142b6dac3",
            "instruction": "imul r9"
          },
          {
            "addr": "142b6dac6",
            "instruction": "mov r8, rdx"
          },
          {
            "addr": "142b6dac9",
            "instruction": "add r8, rcx"
          },
          {
            "addr": "142b6dacc",
            "instruction": "mov rax, r8"
          },
          {
            "addr": "142b6dacf",
            "instruction": "shr rax, 3Fh"
          },
          {
            "addr": "142b6dad3",
            "instruction": "sar r8, 18h"
          },
          {
            "addr": "142b6dad7",
            "instruction": "add r8, rax"
          },
          {
            "addr": "142b6dada",
            "instruction": "imul rax, r8, 16E3600h"
          },
          {
            "addr": "142b6dae1",
            "instruction": "sub rcx, rax"
          },
          {
            "addr": "142b6dae4",
            "instruction": "imul rcx, 3B9ACA00h"
          },
          {
            "addr": "142b6daeb",
            "instruction": "mov rax, rcx"
          },
          {
            "addr": "142b6daee",
            "instruction": "imul r9"
          },
          {
            "addr": "142b6daf1",
            "instruction": "imul rax, r8, 3B9ACA00h"
          },
          {
            "addr": "142b6daf8",
            "instruction": "add rdx, rcx"
          },
          {
            "addr": "142b6dafb",
            "instruction": "mov rcx, rdx"
          },
          {
            "addr": "142b6dafe",
            "instruction": "shr rcx, 3Fh"
          },
          {
            "addr": "142b6db02",
            "instruction": "sar rdx, 18h"
          },
          {
            "addr": "142b6db06",
            "instruction": "add rdx, rcx"
          },
          {
            "addr": "142b6db09",
            "instruction": "add rdx, rax"
          },
          {
            "addr": "142b6db0c",
            "instruction": "mov r12d, [rbp+510h+var_84]"
          },
          {
            "addr": "142b6db13",
            "instruction": "jmp short loc_142B6DB5B",
            "refs": [
              {
                "addr": "0x142b6db5b",
                "name": "loc_142B6DB5B"
              }
            ]
          },
          {
            "addr": "142b6db15",
            "instruction": "mov rcx, rax",
            "label": "loc_142B6DB15"
          },
          {
            "addr": "142b6db18",
            "instruction": "or rcx, r14"
          },
          {
            "addr": "142b6db1b",
            "instruction": "shr rcx, 20h"
          },
          {
            "addr": "142b6db1f",
            "instruction": "jz short loc_142B6DB2B",
            "refs": [
              {
                "addr": "0x142b6db2b",
                "name": "loc_142B6DB2B"
              }
            ]
          },
          {
            "addr": "142b6db21",
            "instruction": "cqo"
          },
          {
            "addr": "142b6db23",
            "instruction": "idiv r14"
          },
          {
            "addr": "142b6db26",
            "instruction": "mov rcx, rax"
          },
          {
            "addr": "142b6db29",
            "instruction": "jmp short loc_142B6DB32",
            "refs": [
              {
                "addr": "0x142b6db32",
                "name": "loc_142B6DB32"
              }
            ]
          },
          {
            "addr": "142b6db2b",
            "instruction": "xor edx, edx",
            "label": "loc_142B6DB2B"
          },
          {
            "addr": "142b6db2d",
            "instruction": "div r14d"
          },
          {
            "addr": "142b6db30",
            "instruction": "mov ecx, eax"
          },
          {
            "addr": "142b6db32",
            "instruction": "imul rax, rdx, 3B9ACA00h",
            "label": "loc_142B6DB32"
          },
          {
            "addr": "142b6db39",
            "instruction": "mov rdx, rax"
          },
          {
            "addr": "142b6db3c",
            "instruction": "or rdx, r14"
          },
          {
            "addr": "142b6db3f",
            "instruction": "shr rdx, 20h"
          },
          {
            "addr": "142b6db43",
            "instruction": "jz short loc_142B6DB4C",
            "refs": [
              {
                "addr": "0x142b6db4c",
                "name": "loc_142B6DB4C"
              }
            ]
          },
          {
            "addr": "142b6db45",
            "instruction": "cqo"
          },
          {
            "addr": "142b6db47",
            "instruction": "idiv r14"
          },
          {
            "addr": "142b6db4a",
            "instruction": "jmp short loc_142B6DB51",
            "refs": [
              {
                "addr": "0x142b6db51",
                "name": "loc_142B6DB51"
              }
            ]
          },
          {
            "addr": "142b6db4c",
            "instruction": "xor edx, edx",
            "label": "loc_142B6DB4C"
          },
          {
            "addr": "142b6db4e",
            "instruction": "div r14d"
          },
          {
            "addr": "142b6db51",
            "instruction": "imul rdx, rcx, 3B9ACA00h",
            "label": "loc_142B6DB51"
          },
          {
            "addr": "142b6db58",
            "instruction": "add rdx, rax"
          },
          {
            "addr": "142b6db5b",
            "instruction": "mov rax, [rbp+510h+Src]",
            "label": "loc_142B6DB5B"
          },
          {
            "addr": "142b6db62",
            "instruction": "mov [rax+128h], rdx"
          },
          {
            "addr": "142b6db69",
            "instruction": "mov rax, [rbp+510h+var_100]"
          },
          {
            "addr": "142b6db70",
            "instruction": "mov rcx, [rbp+510h+var_2A8]"
          },
          {
            "addr": "142b6db77",
            "instruction": "mov rcx, [rcx]"
          },
          {
            "addr": "142b6db7a",
            "instruction": "mov [rax+18h], rcx"
          },
          {
            "addr": "142b6db7e",
            "instruction": "mov rcx, [r15+238h]"
          },
          {
            "addr": "142b6db85",
            "instruction": "mov rax, [rcx]"
          },
          {
            "addr": "142b6db88",
            "instruction": "mov rax, [rax+8]"
          },
          {
            "addr": "142b6db8c",
            "instruction": "lea rdx, [rbp+510h+SRWLock]",
            "label": "loc_142B6DB8C"
          },
          {
            "addr": "142b6db93",
            "instruction": "mov r8d, dword ptr [rbp+510h+var_80]"
          },
          {
            "addr": "142b6db9a",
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
            "addr": "142b6dba0",
            "instruction": "nop"
          },
          {
            "addr": "142b6dba1",
            "instruction": "cmp byte ptr [rbp+510h+SRWLock+4], 1"
          },
          {
            "addr": "142b6dba8",
            "instruction": "jnz short loc_142B6DBC5",
            "refs": [
              {
                "addr": "0x142b6dbc5",
                "name": "loc_142B6DBC5"
              }
            ]
          },
          {
            "addr": "142b6dbaa",
            "instruction": "mov rcx, [rbp+510h+var_100]"
          },
          {
            "addr": "142b6dbb1",
            "instruction": "mov edx, dword ptr [rbp+510h+SRWLock]"
          },
          {
            "addr": "142b6dbb7",
            "instruction": "mov rax, [rcx]"
          },
          {
            "addr": "142b6dbba",
            "instruction": "mov rax, [rax+68h]"
          },
          {
            "addr": "142b6dbbe",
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
            "addr": "142b6dbc4",
            "instruction": "nop"
          },
          {
            "addr": "142b6dbc5",
            "instruction": "mov r14, [rbp+510h+var_100]",
            "label": "loc_142B6DBC5"
          },
          {
            "addr": "142b6dbcc",
            "instruction": "mov rcx, r15"
          },
          {
            "addr": "142b6dbcf",
            "instruction": "call sub_142B71270",
            "refs": [
              {
                "addr": "0x142b71270",
                "name": "sub_142B71270"
              }
            ]
          },
          {
            "addr": "142b6dbd4",
            "instruction": "nop"
          },
          {
            "addr": "142b6dbd5",
            "instruction": "mov rcx, [r14]"
          },
          {
            "addr": "142b6dbd8",
            "instruction": "mov r10, [rcx+20h]"
          },
          {
            "addr": "142b6dbdc",
            "instruction": "mov rcx, r14"
          },
          {
            "addr": "142b6dbdf",
            "instruction": "lea rdx, [rbp+510h+SRWLock]"
          },
          {
            "addr": "142b6dbe6",
            "instruction": "mov r8, rdi"
          },
          {
            "addr": "142b6dbe9",
            "instruction": "mov r9d, eax"
          },
          {
            "addr": "142b6dbec",
            "instruction": "mov rax, r10"
          },
          {
            "addr": "142b6dbef",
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
            "addr": "142b6dbf5",
            "instruction": "nop"
          },
          {
            "addr": "142b6dbf6",
            "instruction": "movzx eax, [rbp+510h+var_1E0]"
          },
          {
            "addr": "142b6dbfd",
            "instruction": "mov [rbp+510h+var_110], al"
          },
          {
            "addr": "142b6dc03",
            "instruction": "cmp al, 1"
          },
          {
            "addr": "142b6dc05",
            "instruction": "jz short loc_142B6DC71",
            "refs": [
              {
                "addr": "0x142b6dc71",
                "name": "loc_142B6DC71"
              }
            ]
          },
          {
            "addr": "142b6dc07",
            "instruction": "movdqu xmm0, xmmword ptr [rbp+510h+SRWLock]"
          },
          {
            "addr": "142b6dc0f",
            "instruction": "movdqu xmm1, [rbp+510h+var_210]"
          },
          {
            "addr": "142b6dc17",
            "instruction": "movups xmm2, [rbp+510h+var_200]"
          },
          {
            "addr": "142b6dc1e",
            "instruction": "movups xmm3, [rbp+510h+var_1F0]"
          },
          {
            "addr": "142b6dc25",
            "instruction": "movdqa [rbp+510h+var_150], xmm0"
          },
          {
            "addr": "142b6dc2d",
            "instruction": "movdqa [rbp+510h+var_140], xmm1"
          },
          {
            "addr": "142b6dc35",
            "instruction": "movups [rbp+510h+var_210], xmm6"
          },
          {
            "addr": "142b6dc3c",
            "instruction": "movups [rbp+510h+var_200], xmm6"
          },
          {
            "addr": "142b6dc43",
            "instruction": "movaps xmmword ptr [rbp+3E0h], xmm2"
          },
          {
            "addr": "142b6dc4a",
            "instruction": "movups [rbp+510h+var_1F0], xmm6"
          },
          {
            "addr": "142b6dc51",
            "instruction": "movaps [rbp+510h+var_120], xmm3"
          },
          {
            "addr": "142b6dc58",
            "instruction": "lea rcx, [rbp+510h+var_210]"
          },
          {
            "addr": "142b6dc5f",
            "instruction": "call sub_1408D8440",
            "refs": [
              {
                "addr": "0x1408d8440",
                "name": "sub_1408D8440"
              }
            ]
          },
          {
            "addr": "142b6dc64",
            "instruction": "test [rbp+510h+var_110], 1"
          },
          {
            "addr": "142b6dc6b",
            "instruction": "jz loc_142B6EBA1",
            "refs": [
              {
                "addr": "0x142b6eba1",
                "name": "loc_142B6EBA1"
              }
            ]
          },
          {
            "addr": "142b6dc71",
            "instruction": "mov rcx, [rbp+510h+var_100]",
            "label": "loc_142B6DC71"
          },
          {
            "addr": "142b6dc78",
            "instruction": "mov r9, [r15+230h]"
          },
          {
            "addr": "142b6dc7f",
            "instruction": "mov [rcx+10h], r12b"
          },
          {
            "addr": "142b6dc83",
            "instruction": "mov rax, [rcx]"
          },
          {
            "addr": "142b6dc86",
            "instruction": "mov rax, [rax+48h]"
          },
          {
            "addr": "142b6dc8a",
            "instruction": "lea rdx, [rbp+510h+SRWLock]",
            "label": "loc_142B6DC8A"
          },
          {
            "addr": "142b6dc91",
            "instruction": "lea r8, [rbp+510h+var_380]"
          },
          {
            "addr": "142b6dc98",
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
            "addr": "142b6dc9e",
            "instruction": "nop"
          },
          {
            "addr": "142b6dc9f",
            "instruction": "movzx eax, [rbp+510h+var_1E0]"
          },
          {
            "addr": "142b6dca6",
            "instruction": "mov [rbp+510h+var_B0], al"
          },
          {
            "addr": "142b6dcac",
            "instruction": "test al, al"
          },
          {
            "addr": "142b6dcae",
            "instruction": "jz short loc_142B6DCBC",
            "refs": [
              {
                "addr": "0x142b6dcbc",
                "name": "loc_142B6DCBC"
              }
            ]
          },
          {
            "addr": "142b6dcb0",
            "instruction": "mov [rbp+510h+var_3D0], 1"
          },
          {
            "addr": "142b6dcb7",
            "instruction": "jmp loc_142B6DED7",
            "refs": [
              {
                "addr": "0x142b6ded7",
                "name": "loc_142B6DED7"
              }
            ]
          },
          {
            "addr": "142b6dcbc",
            "instruction": "movups xmm0, xmmword ptr [rbp+510h+SRWLock]",
            "label": "loc_142B6DCBC"
          },
          {
            "addr": "142b6dcc3",
            "instruction": "movups xmm1, [rbp+510h+var_210]"
          },
          {
            "addr": "142b6dcca",
            "instruction": "movups xmm2, [rbp+510h+var_200]"
          },
          {
            "addr": "142b6dcd1",
            "instruction": "movups xmm3, [rbp+510h+var_1F0]"
          },
          {
            "addr": "142b6dcd8",
            "instruction": "movaps [rbp+510h+var_F0], xmm0"
          },
          {
            "addr": "142b6dcdf",
            "instruction": "movaps [rbp+510h+var_E0], xmm1"
          },
          {
            "addr": "142b6dce6",
            "instruction": "movups [rbp+510h+var_210], xmm6"
          },
          {
            "addr": "142b6dced",
            "instruction": "movups [rbp+510h+var_200], xmm6"
          },
          {
            "addr": "142b6dcf4",
            "instruction": "movaps [rbp+510h+var_D0], xmm2"
          },
          {
            "addr": "142b6dcfb",
            "instruction": "movups [rbp+510h+var_1F0], xmm6"
          },
          {
            "addr": "142b6dd02",
            "instruction": "movaps [rbp+510h+var_C0], xmm3"
          },
          {
            "addr": "142b6dd09",
            "instruction": "lea rcx, [rbp+510h+var_210]"
          },
          {
            "addr": "142b6dd10",
            "instruction": "call sub_1408D8440",
            "refs": [
              {
                "addr": "0x1408d8440",
                "name": "sub_1408D8440"
              }
            ]
          },
          {
            "addr": "142b6dd15",
            "instruction": "movdqu xmm0, cs:xmmword_1503BD5E0",
            "refs": [
              {
                "addr": "0x1503bd5e0",
                "name": "xmmword_1503BD5E0"
              }
            ]
          },
          {
            "addr": "142b6dd1d",
            "instruction": "movdqa [rbp+510h+var_210], xmm0"
          },
          {
            "addr": "142b6dd25",
            "instruction": "movdqu xmm1, xmmword ptr cs:byte_1503BD5D0",
            "refs": [
              {
                "addr": "0x1503bd5d0",
                "name": "byte_1503BD5D0"
              }
            ]
          },
          {
            "addr": "142b6dd2d",
            "instruction": "movdqa xmmword ptr [rbp+510h+SRWLock], xmm1"
          },
          {
            "addr": "142b6dd35",
            "instruction": "mov [rbp+510h+var_1D0], 0"
          },
          {
            "addr": "142b6dd3c",
            "instruction": "mov rdx, qword ptr [rbp+510h+var_E0+8]"
          },
          {
            "addr": "142b6dd43",
            "instruction": "cmp rdx, qword ptr [rbp+510h+var_D0]"
          },
          {
            "addr": "142b6dd4a",
            "instruction": "jz short loc_142B6DD63",
            "refs": [
              {
                "addr": "0x142b6dd63",
                "name": "loc_142B6DD63"
              }
            ]
          },
          {
            "addr": "142b6dd4c",
            "instruction": "movdqu xmmword ptr [rdx+10h], xmm0"
          },
          {
            "addr": "142b6dd51",
            "instruction": "movdqu xmmword ptr [rdx], xmm1"
          },
          {
            "addr": "142b6dd55",
            "instruction": "mov byte ptr [rdx+50h], 0"
          },
          {
            "addr": "142b6dd59",
            "instruction": "add qword ptr [rbp+510h+var_E0+8], 58h ; 'X'"
          },
          {
            "addr": "142b6dd61",
            "instruction": "jmp short loc_142B6DDC5",
            "refs": [
              {
                "addr": "0x142b6ddc5",
                "name": "loc_142B6DDC5"
              }
            ]
          },
          {
            "addr": "142b6dd63",
            "instruction": "lea rcx, [rbp+510h+var_E0]",
            "label": "loc_142B6DD63"
          },
          {
            "addr": "142b6dd6a",
            "instruction": "lea r8, [rbp+510h+SRWLock]"
          },
          {
            "addr": "142b6dd71",
            "instruction": "call sub_1408E9DB0",
            "refs": [
              {
                "addr": "0x1408e9db0",
                "name": "sub_1408E9DB0"
              }
            ]
          },
          {
            "addr": "142b6dd76",
            "instruction": "nop"
          },
          {
            "addr": "142b6dd77",
            "instruction": "cmp [rbp+510h+var_1D0], 1"
          },
          {
            "addr": "142b6dd7e",
            "instruction": "jnz short loc_142B6DDC5",
            "refs": [
              {
                "addr": "0x142b6ddc5",
                "name": "loc_142B6DDC5"
              }
            ]
          },
          {
            "addr": "142b6dd80",
            "instruction": "mov rax, qword ptr [rbp+510h+var_1F0+8]"
          },
          {
            "addr": "142b6dd87",
            "instruction": "cmp rax, 10h"
          },
          {
            "addr": "142b6dd8b",
            "instruction": "jb short loc_142B6DDC5",
            "refs": [
              {
                "addr": "0x142b6ddc5",
                "name": "loc_142B6DDC5"
              }
            ]
          },
          {
            "addr": "142b6dd8d",
            "instruction": "mov rcx, qword ptr [rbp+510h+var_200]"
          },
          {
            "addr": "142b6dd94",
            "instruction": "lea rdx, [rax+1]"
          },
          {
            "addr": "142b6dd98",
            "instruction": "cmp rdx, 1000h"
          },
          {
            "addr": "142b6dd9f",
            "instruction": "jb short loc_142B6DDC0",
            "refs": [
              {
                "addr": "0x142b6ddc0",
                "name": "loc_142B6DDC0"
              }
            ]
          },
          {
            "addr": "142b6dda1",
            "instruction": "mov r8, [rcx-8]"
          },
          {
            "addr": "142b6dda5",
            "instruction": "add rcx, 0FFFFFFFFFFFFFFF8h"
          },
          {
            "addr": "142b6dda9",
            "instruction": "sub rcx, r8"
          },
          {
            "addr": "142b6ddac",
            "instruction": "cmp rcx, 20h ; ' '"
          },
          {
            "addr": "142b6ddb0",
            "instruction": "jnb loc_142B6F239",
            "refs": [
              {
                "addr": "0x142b6f239",
                "name": "loc_142B6F239"
              }
            ]
          },
          {
            "addr": "142b6ddb6",
            "instruction": "add rax, 28h ; '('"
          },
          {
            "addr": "142b6ddba",
            "instruction": "mov rdx, rax"
          },
          {
            "addr": "142b6ddbd",
            "instruction": "mov rcx, r8"
          },
          {
            "addr": "142b6ddc0",
            "instruction": "call sub_1500BAE10",
            "label": "loc_142B6DDC0",
            "refs": [
              {
                "addr": "0x1500bae10",
                "name": "sub_1500BAE10"
              }
            ]
          },
          {
            "addr": "142b6ddc5",
            "instruction": "movdqa xmm0, [rbp+510h+var_F0]",
            "label": "loc_142B6DDC5"
          },
          {
            "addr": "142b6ddcd",
            "instruction": "movdqa xmm1, [rbp+510h+var_E0]"
          },
          {
            "addr": "142b6ddd5",
            "instruction": "movaps xmm2, [rbp+510h+var_D0]"
          },
          {
            "addr": "142b6dddc",
            "instruction": "movaps xmm3, [rbp+510h+var_C0]"
          },
          {
            "addr": "142b6dde3",
            "instruction": "movdqa xmmword ptr [rbp+510h+SRWLock], xmm0"
          },
          {
            "addr": "142b6ddeb",
            "instruction": "movdqa [rbp+510h+var_210], xmm1"
          },
          {
            "addr": "142b6ddf3",
            "instruction": "movaps [rbp+510h+var_E0], xmm6"
          },
          {
            "addr": "142b6ddfa",
            "instruction": "movaps [rbp+510h+var_D0], xmm6"
          },
          {
            "addr": "142b6de01",
            "instruction": "movaps [rbp+510h+var_200], xmm2"
          },
          {
            "addr": "142b6de08",
            "instruction": "movaps [rbp+510h+var_C0], xmm6"
          },
          {
            "addr": "142b6de0f",
            "instruction": "movaps [rbp+510h+var_1F0], xmm3"
          },
          {
            "addr": "142b6de16",
            "instruction": "lea rcx, [rbp+510h+var_410]",
            "label": "loc_142B6DE16"
          },
          {
            "addr": "142b6de1d",
            "instruction": "lea rdx, [rbp+510h+SRWLock]"
          },
          {
            "addr": "142b6de24",
            "instruction": "call sub_1408AF940",
            "refs": [
              {
                "addr": "0x1408af940",
                "name": "sub_1408AF940"
              }
            ]
          },
          {
            "addr": "142b6de29",
            "instruction": "nop"
          },
          {
            "addr": "142b6de2a",
            "instruction": "test [rbp+510h+var_B0], 1",
            "label": "loc_142B6DE2A"
          },
          {
            "addr": "142b6de31",
            "instruction": "jnz loc_142B6DED7",
            "refs": [
              {
                "addr": "0x142b6ded7",
                "name": "loc_142B6DED7"
              }
            ]
          },
          {
            "addr": "142b6de37",
            "instruction": "mov r14, qword ptr [rbp+510h+var_D0+8]"
          },
          {
            "addr": "142b6de3e",
            "instruction": "test r14, r14"
          },
          {
            "addr": "142b6de41",
            "instruction": "jz loc_142B6DECB",
            "refs": [
              {
                "addr": "0x142b6decb",
                "name": "loc_142B6DECB"
              }
            ]
          },
          {
            "addr": "142b6de47",
            "instruction": "mov rsi, qword ptr [rbp+510h+var_C0]"
          },
          {
            "addr": "142b6de4e",
            "instruction": "cmp r14, rsi"
          },
          {
            "addr": "142b6de51",
            "instruction": "jz short loc_142B6DE7B",
            "refs": [
              {
                "addr": "0x142b6de7b",
                "name": "loc_142B6DE7B"
              }
            ]
          },
          {
            "addr": "142b6de53",
            "instruction": "lea r13, [rbp+510h+var_D0+8]"
          },
          {
            "addr": "142b6de5a",
            "instruction": "nop word ptr [rax+rax+00h]"
          },
          {
            "addr": "142b6de60",
            "instruction": "mov rcx, r13",
            "label": "loc_142B6DE60"
          },
          {
            "addr": "142b6de63",
            "instruction": "mov rdx, r14"
          },
          {
            "addr": "142b6de66",
            "instruction": "call sub_1408D8380",
            "refs": [
              {
                "addr": "0x1408d8380",
                "name": "sub_1408D8380"
              }
            ]
          },
          {
            "addr": "142b6de6b",
            "instruction": "add r14, 40h ; '@'"
          },
          {
            "addr": "142b6de6f",
            "instruction": "cmp r14, rsi"
          },
          {
            "addr": "142b6de72",
            "instruction": "jnz short loc_142B6DE60",
            "refs": [
              {
                "addr": "0x142b6de60",
                "name": "loc_142B6DE60"
              }
            ]
          },
          {
            "addr": "142b6de74",
            "instruction": "mov r14, qword ptr [rbp+510h+var_D0+8]"
          },
          {
            "addr": "142b6de7b",
            "instruction": "mov rdx, qword ptr [rbp+510h+var_C0+8]",
            "label": "loc_142B6DE7B"
          },
          {
            "addr": "142b6de82",
            "instruction": "sub rdx, r14"
          },
          {
            "addr": "142b6de85",
            "instruction": "cmp rdx, 1000h"
          },
          {
            "addr": "142b6de8c",
            "instruction": "lea rsi, [rbp+510h+var_2C8]"
          },
          {
            "addr": "142b6de93",
            "instruction": "jb short loc_142B6DEB1",
            "refs": [
              {
                "addr": "0x142b6deb1",
                "name": "loc_142B6DEB1"
              }
            ]
          },
          {
            "addr": "142b6de95",
            "instruction": "mov rax, [r14-8]"
          },
          {
            "addr": "142b6de99",
            "instruction": "add r14, 0FFFFFFFFFFFFFFF8h"
          },
          {
            "addr": "142b6de9d",
            "instruction": "sub r14, rax"
          },
          {
            "addr": "142b6dea0",
            "instruction": "cmp r14, 20h ; ' '"
          },
          {
            "addr": "142b6dea4",
            "instruction": "jnb loc_142B6F239",
            "refs": [
              {
                "addr": "0x142b6f239",
                "name": "loc_142B6F239"
              }
            ]
          },
          {
            "addr": "142b6deaa",
            "instruction": "or rdx, 27h"
          },
          {
            "addr": "142b6deae",
            "instruction": "mov r14, rax"
          },
          {
            "addr": "142b6deb1",
            "instruction": "mov rcx, r14",
            "label": "loc_142B6DEB1"
          },
          {
            "addr": "142b6deb4",
            "instruction": "call sub_1500BAE10",
            "refs": [
              {
                "addr": "0x1500bae10",
                "name": "sub_1500BAE10"
              }
            ]
          },
          {
            "addr": "142b6deb9",
            "instruction": "lea rax, [rbp+510h+var_D0+8]"
          },
          {
            "addr": "142b6dec0",
            "instruction": "movups xmmword ptr [rax], xmm6"
          },
          {
            "addr": "142b6dec3",
            "instruction": "mov qword ptr [rax+10h], 0"
          },
          {
            "addr": "142b6decb",
            "instruction": "lea rcx, [rbp+510h+var_E0]",
            "label": "loc_142B6DECB"
          },
          {
            "addr": "142b6ded2",
            "instruction": "call sub_1408D8440",
            "refs": [
              {
                "addr": "0x1408d8440",
                "name": "sub_1408D8440"
              }
            ]
          },
          {
            "addr": "142b6ded7",
            "instruction": "movzx eax, [rbp+510h+var_3D0]",
            "label": "loc_142B6DED7"
          },
          {
            "addr": "142b6dede",
            "instruction": "mov [rbp+510h+var_230], al"
          },
          {
            "addr": "142b6dee4",
            "instruction": "cmp al, 1"
          },
          {
            "addr": "142b6dee6",
            "instruction": "jz short loc_142B6DF52",
            "refs": [
              {
                "addr": "0x142b6df52",
                "name": "loc_142B6DF52"
              }
            ]
          },
          {
            "addr": "142b6dee8",
            "instruction": "movdqu xmm0, [rbp+510h+var_410]"
          },
          {
            "addr": "142b6def0",
            "instruction": "movdqu xmm1, [rbp+510h+var_400]"
          },
          {
            "addr": "142b6def8",
            "instruction": "movups xmm2, [rbp+510h+var_3F0]"
          },
          {
            "addr": "142b6deff",
            "instruction": "movups xmm3, [rbp+510h+var_3E0]"
          },
          {
            "addr": "142b6df06",
            "instruction": "movdqa [rbp+510h+var_270], xmm0"
          },
          {
            "addr": "142b6df0e",
            "instruction": "movdqa [rbp+510h+var_260], xmm1"
          },
          {
            "addr": "142b6df16",
            "instruction": "movups [rbp+510h+var_400], xmm6"
          },
          {
            "addr": "142b6df1d",
            "instruction": "movups [rbp+510h+var_3F0], xmm6"
          },
          {
            "addr": "142b6df24",
            "instruction": "movaps [rbp+510h+var_250], xmm2"
          },
          {
            "addr": "142b6df2b",
            "instruction": "movups [rbp+510h+var_3E0], xmm6"
          },
          {
            "addr": "142b6df32",
            "instruction": "movaps [rbp+510h+var_240], xmm3"
          },
          {
            "addr": "142b6df39",
            "instruction": "lea rcx, [rbp+510h+var_400]"
          },
          {
            "addr": "142b6df40",
            "instruction": "call sub_1408D8440",
            "refs": [
              {
                "addr": "0x1408d8440",
                "name": "sub_1408D8440"
              }
            ]
          },
          {
            "addr": "142b6df45",
            "instruction": "test [rbp+510h+var_230], 1"
          },
          {
            "addr": "142b6df4c",
            "instruction": "jz loc_142B6EC18",
            "refs": [
              {
                "addr": "0x142b6ec18",
                "name": "loc_142B6EC18"
              }
            ]
          },
          {
            "addr": "142b6df52",
            "instruction": "mov [rbp+510h+var_388], 1",
            "label": "loc_142B6DF52"
          },
          {
            "addr": "142b6df59",
            "instruction": "test [rbp+510h+var_110], 1",
            "label": "loc_142B6DF59"
          },
          {
            "addr": "142b6df60",
            "instruction": "jnz loc_142B6E007",
            "refs": [
              {
                "addr": "0x142b6e007",
                "name": "loc_142B6E007"
              }
            ]
          },
          {
            "addr": "142b6df66",
            "instruction": "mov r14, [rbp+510h+var_128]"
          },
          {
            "addr": "142b6df6d",
            "instruction": "test r14, r14"
          },
          {
            "addr": "142b6df70",
            "instruction": "jz loc_142B6DFFB",
            "refs": [
              {
                "addr": "0x142b6dffb",
                "name": "loc_142B6DFFB"
              }
            ]
          },
          {
            "addr": "142b6df76",
            "instruction": "mov rsi, qword ptr [rbp+510h+var_120]"
          },
          {
            "addr": "142b6df7d",
            "instruction": "cmp r14, rsi"
          },
          {
            "addr": "142b6df80",
            "instruction": "jz short loc_142B6DFAB",
            "refs": [
              {
                "addr": "0x142b6dfab",
                "name": "loc_142B6DFAB"
              }
            ]
          },
          {
            "addr": "142b6df82",
            "instruction": "lea r13, [rbp+510h+var_128]"
          },
          {
            "addr": "142b6df89",
            "instruction": "nop dword ptr [rax+00000000h]"
          },
          {
            "addr": "142b6df90",
            "instruction": "mov rcx, r13",
            "label": "loc_142B6DF90"
          },
          {
            "addr": "142b6df93",
            "instruction": "mov rdx, r14"
          },
          {
            "addr": "142b6df96",
            "instruction": "call sub_1408D8380",
            "refs": [
              {
                "addr": "0x1408d8380",
                "name": "sub_1408D8380"
              }
            ]
          },
          {
            "addr": "142b6df9b",
            "instruction": "add r14, 40h ; '@'"
          },
          {
            "addr": "142b6df9f",
            "instruction": "cmp r14, rsi"
          },
          {
            "addr": "142b6dfa2",
            "instruction": "jnz short loc_142B6DF90",
            "refs": [
              {
                "addr": "0x142b6df90",
                "name": "loc_142B6DF90"
              }
            ]
          },
          {
            "addr": "142b6dfa4",
            "instruction": "mov r14, [rbp+510h+var_128]"
          },
          {
            "addr": "142b6dfab",
            "instruction": "mov rdx, qword ptr [rbp+510h+var_120+8]",
            "label": "loc_142B6DFAB"
          },
          {
            "addr": "142b6dfb2",
            "instruction": "sub rdx, r14"
          },
          {
            "addr": "142b6dfb5",
            "instruction": "cmp rdx, 1000h"
          },
          {
            "addr": "142b6dfbc",
            "instruction": "lea rsi, [rbp+510h+var_2C8]"
          },
          {
            "addr": "142b6dfc3",
            "instruction": "jb short loc_142B6DFE1",
            "refs": [
              {
                "addr": "0x142b6dfe1",
                "name": "loc_142B6DFE1"
              }
            ]
          },
          {
            "addr": "142b6dfc5",
            "instruction": "mov rax, [r14-8]"
          },
          {
            "addr": "142b6dfc9",
            "instruction": "add r14, 0FFFFFFFFFFFFFFF8h"
          },
          {
            "addr": "142b6dfcd",
            "instruction": "sub r14, rax"
          },
          {
            "addr": "142b6dfd0",
            "instruction": "cmp r14, 20h ; ' '"
          },
          {
            "addr": "142b6dfd4",
            "instruction": "jnb loc_142B6F239",
            "refs": [
              {
                "addr": "0x142b6f239",
                "name": "loc_142B6F239"
              }
            ]
          },
          {
            "addr": "142b6dfda",
            "instruction": "or rdx, 27h"
          },
          {
            "addr": "142b6dfde",
            "instruction": "mov r14, rax"
          },
          {
            "addr": "142b6dfe1",
            "instruction": "mov rcx, r14",
            "label": "loc_142B6DFE1"
          },
          {
            "addr": "142b6dfe4",
            "instruction": "call sub_1500BAE10",
            "refs": [
              {
                "addr": "0x1500bae10",
                "name": "sub_1500BAE10"
              }
            ]
          },
          {
            "addr": "142b6dfe9",
            "instruction": "lea rax, [rbp+510h+var_128]"
          },
          {
            "addr": "142b6dff0",
            "instruction": "movups xmmword ptr [rax], xmm6"
          },
          {
            "addr": "142b6dff3",
            "instruction": "mov qword ptr [rax+10h], 0"
          },
          {
            "addr": "142b6dffb",
            "instruction": "lea rcx, [rbp+510h+var_140]",
            "label": "loc_142B6DFFB"
          },
          {
            "addr": "142b6e002",
            "instruction": "call sub_1408D8440",
            "refs": [
              {
                "addr": "0x1408d8440",
                "name": "sub_1408D8440"
              }
            ]
          },
          {
            "addr": "142b6e007",
            "instruction": "mov rax, 0ED1AFA7A94A41F64h",
            "label": "loc_142B6E007"
          },
          {
            "addr": "142b6e011",
            "instruction": "mov [rbp+510h+var_460], rax"
          },
          {
            "addr": "142b6e018",
            "instruction": "lea rax, asc_150B8482D+0Fh; \"-\""
          },
          {
            "addr": "142b6e01f",
            "instruction": "mov [rbp+510h+var_458], rax"
          },
          {
            "addr": "142b6e026",
            "instruction": "mov [rbp+510h+var_450], 1"
          },
          {
            "addr": "142b6e031",
            "instruction": "mov [rbp+510h+var_448], 184h"
          },
          {
            "addr": "142b6e03b",
            "instruction": "lea rax, sub_1408E3B90",
            "refs": [
              {
                "addr": "0x1408e3b90",
                "name": "sub_1408E3B90"
              }
            ]
          },
          {
            "addr": "142b6e042",
            "instruction": "mov [rbp+510h+var_430], rax"
          },
          {
            "addr": "142b6e049",
            "instruction": "lea rax, sub_140CE7750",
            "refs": [
              {
                "addr": "0x140ce7750",
                "name": "sub_140CE7750"
              }
            ]
          },
          {
            "addr": "142b6e050",
            "instruction": "mov [rbp+510h+var_428], rax"
          },
          {
            "addr": "142b6e057",
            "instruction": "lea rax, [rbp+510h+var_460]"
          },
          {
            "addr": "142b6e05e",
            "instruction": "mov [rsp+590h+Reserved], rax"
          },
          {
            "addr": "142b6e063",
            "instruction": "lea rcx, [rbp+510h+var_3C8]"
          },
          {
            "addr": "142b6e06a",
            "instruction": "mov edx, 8"
          },
          {
            "addr": "142b6e06f",
            "instruction": "mov r8d, 6"
          },
          {
            "addr": "142b6e075",
            "instruction": "lea r9, [rbp+510h+var_430]"
          }
        ],
        "stack_frame": [
          {
            "name": "var_5E8",
            "offset": "0x150",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_580",
            "offset": "0x1b8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "Reserved",
            "offset": "0x1c8",
            "size": "0x8",
            "type": "uintptr_t"
          },
          {
            "name": "var_568",
            "offset": "0x1d0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_560",
            "offset": "0x1d8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_558",
            "offset": "0x1e0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_550",
            "offset": "0x1e8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_548",
            "offset": "0x1f0",
            "size": "0x4",
            "type": "_DWORD"
          },
          {
            "name": "var_540",
            "offset": "0x1f8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_538",
            "offset": "0x200",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_530",
            "offset": "0x208",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_528",
            "offset": "0x210",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_516",
            "offset": "0x222",
            "size": "0x2",
            "type": "_WORD"
          },
          {
            "name": "var_514",
            "offset": "0x224",
            "size": "0x4",
            "type": "_DWORD"
          },
          {
            "name": "var_510",
            "offset": "0x228",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_498",
            "offset": "0x2a0",
            "size": "0x4",
            "type": "_DWORD"
          },
          {
            "name": "var_490",
            "offset": "0x2a8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_488",
            "offset": "0x2b0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_480",
            "offset": "0x2b8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_470",
            "offset": "0x2c8",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_468",
            "offset": "0x2d0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_460",
            "offset": "0x2d8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_458",
            "offset": "0x2e0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_450",
            "offset": "0x2e8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_448",
            "offset": "0x2f0",
            "size": "0x4",
            "type": "_DWORD"
          },
          {
            "name": "var_440",
            "offset": "0x2f8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_438",
            "offset": "0x300",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_430",
            "offset": "0x308",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_428",
            "offset": "0x310",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_420",
            "offset": "0x318",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_418",
            "offset": "0x320",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_410",
            "offset": "0x328",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_400",
            "offset": "0x338",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_3F0",
            "offset": "0x348",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_3E0",
            "offset": "0x358",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_3D0",
            "offset": "0x368",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_3C8",
            "offset": "0x370",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_3C0",
            "offset": "0x378",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_3B8",
            "offset": "0x380",
            "size": "0x18",
            "type": "char[24]"
          },
          {
            "name": "var_3A0",
            "offset": "0x398",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_398",
            "offset": "0x3a0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_390",
            "offset": "0x3a8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_388",
            "offset": "0x3b0",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_380",
            "offset": "0x3b8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_378",
            "offset": "0x3c0",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_368",
            "offset": "0x3d0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_360",
            "offset": "0x3d8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_358",
            "offset": "0x3e0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_350",
            "offset": "0x3e8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_348",
            "offset": "0x3f0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_340",
            "offset": "0x3f8",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_338",
            "offset": "0x400",
            "size": "0x8",
            "type": "char[8]"
          },
          {
            "name": "var_330",
            "offset": "0x408",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_320",
            "offset": "0x418",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_318",
            "offset": "0x420",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_310",
            "offset": "0x428",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_308",
            "offset": "0x430",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_300",
            "offset": "0x438",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2F8",
            "offset": "0x440",
            "size": "0x8",
            "type": "_Mtx_t"
          },
          {
            "name": "var_2F0",
            "offset": "0x448",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_2E0",
            "offset": "0x458",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_2C8",
            "offset": "0x470",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2C0",
            "offset": "0x478",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_2B0",
            "offset": "0x488",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_2A8",
            "offset": "0x490",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2A0",
            "offset": "0x498",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_298",
            "offset": "0x4a0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_290",
            "offset": "0x4a8",
            "size": "0x10",
            "type": "void *[2]"
          },
          {
            "name": "var_280",
            "offset": "0x4b8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_270",
            "offset": "0x4c8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_260",
            "offset": "0x4d8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_250",
            "offset": "0x4e8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_240",
            "offset": "0x4f8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_230",
            "offset": "0x508",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "SRWLock",
            "offset": "0x518",
            "size": "0x10",
            "type": "PSRWLOCK[2]"
          },
          {
            "name": "var_210",
            "offset": "0x528",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_200",
            "offset": "0x538",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_1F0",
            "offset": "0x548",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_1E0",
            "offset": "0x558",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_1D0",
            "offset": "0x568",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_170",
            "offset": "0x5c8",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_168",
            "offset": "0x5d0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_160",
            "offset": "0x5d8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_150",
            "offset": "0x5e8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_140",
            "offset": "0x5f8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_128",
            "offset": "0x610",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_120",
            "offset": "0x618",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_110",
            "offset": "0x628",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_108",
            "offset": "0x630",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_100",
            "offset": "0x638",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_F8",
            "offset": "0x640",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_F0",
            "offset": "0x648",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_E0",
            "offset": "0x658",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_D0",
            "offset": "0x668",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_C0",
            "offset": "0x678",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_B0",
            "offset": "0x688",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_9C",
            "offset": "0x69c",
            "size": "0x4",
            "type": "_DWORD"
          },
          {
            "name": "var_98",
            "offset": "0x6a0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_90",
            "offset": "0x6a8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_84",
            "offset": "0x6b4",
            "size": "0x4",
            "type": "_DWORD"
          },
          {
            "name": "var_80",
            "offset": "0x6b8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_72",
            "offset": "0x6c6",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_71",
            "offset": "0x6c7",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "Src",
            "offset": "0x6c8",
            "size": "0x8",
            "type": "void *"
          },
          {
            "name": "var_61",
            "offset": "0x6d7",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_60",
            "offset": "0x6d8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_50",
            "offset": "0x6e8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "__saved_registers",
            "offset": "0x738",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "__return_address",
            "offset": "0x740",
            "size": "0x8",
            "type": "_UNKNOWN *"
          },
          {
            "name": "arg_8",
            "offset": "0x750",
            "size": "0x8",
            "type": "_QWORD"
          }
        ],
        "return_type": "int",
        "arguments": [
          {
            "name": "arg0",
            "type": "__int64 *"
          },
          {
            "name": "arg1",
            "type": "__m128i *"
          }
        ]
      },
      "instruction_count": 300,
      "total_instructions": null,
      "cursor": {
        "next": 1200
      }
    },
    {
      "addr": "0x142B6C910",
      "asm": {
        "name": "sub_142B6C910",
        "start_ea": "0x142b6c910",
        "segment": ".text",
        "lines": [
          {
            "addr": "142b6e07c",
            "instruction": "call sub_140CE7680",
            "refs": [
              {
                "addr": "0x140ce7680",
                "name": "sub_140CE7680"
              }
            ]
          },
          {
            "addr": "142b6e081",
            "instruction": "movzx ecx, byte ptr [rax+40h]"
          },
          {
            "addr": "142b6e085",
            "instruction": "mov [rbp+510h+var_2B0], cl"
          },
          {
            "addr": "142b6e08b",
            "instruction": "test cl, cl"
          },
          {
            "addr": "142b6e08d",
            "instruction": "jnz short loc_142B6E0CA",
            "refs": [
              {
                "addr": "0x142b6e0ca",
                "name": "loc_142B6E0CA"
              }
            ]
          },
          {
            "addr": "142b6e08f",
            "instruction": "movups xmm0, xmmword ptr [rax]"
          },
          {
            "addr": "142b6e092",
            "instruction": "movaps [rbp+510h+var_2F0], xmm0"
          },
          {
            "addr": "142b6e099",
            "instruction": "movups xmm0, xmmword ptr [rax+10h]"
          },
          {
            "addr": "142b6e09d",
            "instruction": "movdqu xmm1, xmmword ptr [rax+20h]"
          },
          {
            "addr": "142b6e0a2",
            "instruction": "movups xmmword ptr [rax+10h], xmm6"
          },
          {
            "addr": "142b6e0a6",
            "instruction": "movups xmmword ptr [rax+20h], xmm6"
          },
          {
            "addr": "142b6e0aa",
            "instruction": "movaps [rbp+510h+var_2E0], xmm0"
          },
          {
            "addr": "142b6e0b1",
            "instruction": "movdqa xmmword ptr [rbp+240h], xmm1"
          },
          {
            "addr": "142b6e0b9",
            "instruction": "movdqu xmm0, xmmword ptr [rax+30h]"
          },
          {
            "addr": "142b6e0be",
            "instruction": "movups xmmword ptr [rax+30h], xmm6"
          },
          {
            "addr": "142b6e0c2",
            "instruction": "movdqa [rbp+510h+var_2C0], xmm0"
          },
          {
            "addr": "142b6e0ca",
            "instruction": "cmp [rbp+510h+var_388], 0",
            "label": "loc_142B6E0CA"
          },
          {
            "addr": "142b6e0d1",
            "instruction": "jnz loc_142B6E177",
            "refs": [
              {
                "addr": "0x142b6e177",
                "name": "loc_142B6E177"
              }
            ]
          },
          {
            "addr": "142b6e0d7",
            "instruction": "mov r14, [rbp+510h+var_3A0]"
          },
          {
            "addr": "142b6e0de",
            "instruction": "test r14, r14"
          },
          {
            "addr": "142b6e0e1",
            "instruction": "jz loc_142B6E16B",
            "refs": [
              {
                "addr": "0x142b6e16b",
                "name": "loc_142B6E16B"
              }
            ]
          },
          {
            "addr": "142b6e0e7",
            "instruction": "mov rsi, [rbp+510h+var_398]"
          },
          {
            "addr": "142b6e0ee",
            "instruction": "cmp r14, rsi"
          },
          {
            "addr": "142b6e0f1",
            "instruction": "jz short loc_142B6E11B",
            "refs": [
              {
                "addr": "0x142b6e11b",
                "name": "loc_142B6E11B"
              }
            ]
          },
          {
            "addr": "142b6e0f3",
            "instruction": "lea r13, [rbp+510h+var_3A0]"
          },
          {
            "addr": "142b6e0fa",
            "instruction": "nop word ptr [rax+rax+00h]"
          },
          {
            "addr": "142b6e100",
            "instruction": "mov rcx, r13",
            "label": "loc_142B6E100"
          },
          {
            "addr": "142b6e103",
            "instruction": "mov rdx, r14"
          },
          {
            "addr": "142b6e106",
            "instruction": "call sub_1408D8380",
            "refs": [
              {
                "addr": "0x1408d8380",
                "name": "sub_1408D8380"
              }
            ]
          },
          {
            "addr": "142b6e10b",
            "instruction": "add r14, 40h ; '@'"
          },
          {
            "addr": "142b6e10f",
            "instruction": "cmp r14, rsi"
          },
          {
            "addr": "142b6e112",
            "instruction": "jnz short loc_142B6E100",
            "refs": [
              {
                "addr": "0x142b6e100",
                "name": "loc_142B6E100"
              }
            ]
          },
          {
            "addr": "142b6e114",
            "instruction": "mov r14, [rbp+510h+var_3A0]"
          },
          {
            "addr": "142b6e11b",
            "instruction": "mov rdx, [rbp+510h+var_390]",
            "label": "loc_142B6E11B"
          },
          {
            "addr": "142b6e122",
            "instruction": "sub rdx, r14"
          },
          {
            "addr": "142b6e125",
            "instruction": "cmp rdx, 1000h"
          },
          {
            "addr": "142b6e12c",
            "instruction": "lea rsi, [rbp+510h+var_2C8]"
          },
          {
            "addr": "142b6e133",
            "instruction": "jb short loc_142B6E151",
            "refs": [
              {
                "addr": "0x142b6e151",
                "name": "loc_142B6E151"
              }
            ]
          },
          {
            "addr": "142b6e135",
            "instruction": "mov rax, [r14-8]"
          },
          {
            "addr": "142b6e139",
            "instruction": "add r14, 0FFFFFFFFFFFFFFF8h"
          },
          {
            "addr": "142b6e13d",
            "instruction": "sub r14, rax"
          },
          {
            "addr": "142b6e140",
            "instruction": "cmp r14, 20h ; ' '"
          },
          {
            "addr": "142b6e144",
            "instruction": "jnb loc_142B6F239",
            "refs": [
              {
                "addr": "0x142b6f239",
                "name": "loc_142B6F239"
              }
            ]
          },
          {
            "addr": "142b6e14a",
            "instruction": "or rdx, 27h"
          },
          {
            "addr": "142b6e14e",
            "instruction": "mov r14, rax"
          },
          {
            "addr": "142b6e151",
            "instruction": "mov rcx, r14",
            "label": "loc_142B6E151"
          },
          {
            "addr": "142b6e154",
            "instruction": "call sub_1500BAE10",
            "refs": [
              {
                "addr": "0x1500bae10",
                "name": "sub_1500BAE10"
              }
            ]
          },
          {
            "addr": "142b6e159",
            "instruction": "lea rax, [rbp+510h+var_3A0]"
          },
          {
            "addr": "142b6e160",
            "instruction": "movups xmmword ptr [rax], xmm6"
          },
          {
            "addr": "142b6e163",
            "instruction": "mov qword ptr [rax+10h], 0"
          },
          {
            "addr": "142b6e16b",
            "instruction": "lea rcx, [rbp+510h+var_3B8]",
            "label": "loc_142B6E16B"
          },
          {
            "addr": "142b6e172",
            "instruction": "call sub_1408D8440",
            "refs": [
              {
                "addr": "0x1408d8440",
                "name": "sub_1408D8440"
              }
            ]
          },
          {
            "addr": "142b6e177",
            "instruction": "cmp dword ptr [rbp+510h+var_80], 9Ch",
            "label": "loc_142B6E177"
          },
          {
            "addr": "142b6e181",
            "instruction": "jnz short loc_142B6E1CC",
            "refs": [
              {
                "addr": "0x142b6e1cc",
                "name": "loc_142B6E1CC"
              }
            ]
          },
          {
            "addr": "142b6e183",
            "instruction": "mov rax, [rbp+510h+var_F8]"
          },
          {
            "addr": "142b6e18a",
            "instruction": "test rax, rax"
          },
          {
            "addr": "142b6e18d",
            "instruction": "jz short loc_142B6E1CC",
            "refs": [
              {
                "addr": "0x142b6e1cc",
                "name": "loc_142B6E1CC"
              }
            ]
          },
          {
            "addr": "142b6e18f",
            "instruction": "lock inc dword ptr [rax+8]"
          },
          {
            "addr": "142b6e193",
            "instruction": "mov r14, [rbp+510h+var_F8]"
          },
          {
            "addr": "142b6e19a",
            "instruction": "test r14, r14"
          },
          {
            "addr": "142b6e19d",
            "instruction": "jz short loc_142B6E1CC",
            "refs": [
              {
                "addr": "0x142b6e1cc",
                "name": "loc_142B6E1CC"
              }
            ]
          },
          {
            "addr": "142b6e19f",
            "instruction": "lock dec dword ptr [r14+8]"
          },
          {
            "addr": "142b6e1a4",
            "instruction": "jnz short loc_142B6E1CC",
            "refs": [
              {
                "addr": "0x142b6e1cc",
                "name": "loc_142B6E1CC"
              }
            ]
          },
          {
            "addr": "142b6e1a6",
            "instruction": "mov rax, [r14]"
          },
          {
            "addr": "142b6e1a9",
            "instruction": "mov rax, [rax]"
          },
          {
            "addr": "142b6e1ac",
            "instruction": "mov rcx, r14"
          },
          {
            "addr": "142b6e1af",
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
            "addr": "142b6e1b5",
            "instruction": "lock dec dword ptr [r14+0Ch]"
          },
          {
            "addr": "142b6e1ba",
            "instruction": "jnz short loc_142B6E1CC",
            "refs": [
              {
                "addr": "0x142b6e1cc",
                "name": "loc_142B6E1CC"
              }
            ]
          },
          {
            "addr": "142b6e1bc",
            "instruction": "mov rax, [r14]"
          },
          {
            "addr": "142b6e1bf",
            "instruction": "mov rax, [rax+8]"
          },
          {
            "addr": "142b6e1c3",
            "instruction": "mov rcx, r14"
          },
          {
            "addr": "142b6e1c6",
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
            "addr": "142b6e1cc",
            "instruction": "mov [rbp+510h+var_72], 0",
            "label": "loc_142B6E1CC"
          },
          {
            "addr": "142b6e1d3",
            "instruction": "mov rcx, qword ptr [rbp+510h+var_160]"
          },
          {
            "addr": "142b6e1da",
            "instruction": "test rcx, rcx"
          },
          {
            "addr": "142b6e1dd",
            "instruction": "lea r14, [rbp+510h+var_200+8]"
          },
          {
            "addr": "142b6e1e4",
            "instruction": "jz short loc_142B6E257",
            "refs": [
              {
                "addr": "0x142b6e257",
                "name": "loc_142B6E257"
              }
            ]
          },
          {
            "addr": "142b6e1e6",
            "instruction": "mov rax, [rcx]"
          },
          {
            "addr": "142b6e1e9",
            "instruction": "mov rax, [rax+8]"
          },
          {
            "addr": "142b6e1ed",
            "instruction": "mov r10, cs:__guard_dispatch_icall_fptr",
            "refs": [
              {
                "addr": "0x150cc7010",
                "name": "__guard_dispatch_icall_fptr"
              }
            ]
          },
          {
            "addr": "142b6e1f4",
            "instruction": "lea rdx, [rbp+510h+var_72]",
            "label": "loc_142B6E1F4"
          },
          {
            "addr": "142b6e1fb",
            "instruction": "mov [rsp+590h+Reserved], rdx"
          },
          {
            "addr": "142b6e200",
            "instruction": "mov edx, dword ptr [rbp+510h+var_80]"
          },
          {
            "addr": "142b6e206",
            "instruction": "mov r8d, [rbp+510h+var_9C]"
          },
          {
            "addr": "142b6e20d",
            "instruction": "lea r9, [rbp+510h+var_2F0]"
          },
          {
            "addr": "142b6e214",
            "instruction": "call r10 ; _guard_dispatch_icall_nop",
            "refs": [
              {
                "addr": "0x1500ca380",
                "name": "_guard_dispatch_icall_nop"
              }
            ]
          },
          {
            "addr": "142b6e217",
            "instruction": "mov [rbp+510h+var_84], eax"
          },
          {
            "addr": "142b6e21d",
            "instruction": "cmp [rbp+510h+var_84], 0"
          },
          {
            "addr": "142b6e224",
            "instruction": "jz short loc_142B6E257",
            "refs": [
              {
                "addr": "0x142b6e257",
                "name": "loc_142B6E257"
              }
            ]
          },
          {
            "addr": "142b6e226",
            "instruction": "test [rbp+510h+var_2B0], 1"
          },
          {
            "addr": "142b6e22d",
            "instruction": "jz loc_142B6E3DB",
            "refs": [
              {
                "addr": "0x142b6e3db",
                "name": "loc_142B6E3DB"
              }
            ]
          },
          {
            "addr": "142b6e233",
            "instruction": "mov rcx, qword ptr [rbp+510h+var_160]"
          },
          {
            "addr": "142b6e23a",
            "instruction": "mov rax, [rcx]"
          },
          {
            "addr": "142b6e23d",
            "instruction": "mov rax, [rax+18h]"
          },
          {
            "addr": "142b6e241",
            "instruction": "lea rdx, [rbp+510h+SRWLock]"
          },
          {
            "addr": "142b6e248",
            "instruction": "mov r8d, r12d"
          },
          {
            "addr": "142b6e24b",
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
            "addr": "142b6e251",
            "instruction": "nop"
          },
          {
            "addr": "142b6e252",
            "instruction": "jmp loc_142B6E462",
            "refs": [
              {
                "addr": "0x142b6e462",
                "name": "loc_142B6E462"
              }
            ]
          },
          {
            "addr": "142b6e257",
            "instruction": "mov rcx, [rbp+510h+var_98]",
            "label": "loc_142B6E257"
          },
          {
            "addr": "142b6e25e",
            "instruction": "mov rax, [rcx]"
          },
          {
            "addr": "142b6e261",
            "instruction": "mov rax, [rax+30h]"
          },
          {
            "addr": "142b6e265",
            "instruction": "mov r10, cs:__guard_dispatch_icall_fptr",
            "refs": [
              {
                "addr": "0x150cc7010",
                "name": "__guard_dispatch_icall_fptr"
              }
            ]
          },
          {
            "addr": "142b6e26c",
            "instruction": "mov edx, [rbp+510h+var_9C]"
          },
          {
            "addr": "142b6e272",
            "instruction": "mov byte ptr [rsp+590h+Reserved], dl"
          },
          {
            "addr": "142b6e276",
            "instruction": "mov rdx, [rbp+510h+Src]"
          },
          {
            "addr": "142b6e27d",
            "instruction": "mov r8d, dword ptr [rbp+510h+var_80]"
          },
          {
            "addr": "142b6e284",
            "instruction": "mov r9d, r12d"
          },
          {
            "addr": "142b6e287",
            "instruction": "call r10 ; _guard_dispatch_icall_nop",
            "refs": [
              {
                "addr": "0x1500ca380",
                "name": "_guard_dispatch_icall_nop"
              }
            ]
          },
          {
            "addr": "142b6e28a",
            "instruction": "nop"
          },
          {
            "addr": "142b6e28b",
            "instruction": "mov rax, [rbp+510h+var_100]"
          },
          {
            "addr": "142b6e292",
            "instruction": "mov rcx, [rax+20h]"
          },
          {
            "addr": "142b6e296",
            "instruction": "test rcx, rcx"
          },
          {
            "addr": "142b6e299",
            "instruction": "jz short loc_142B6E2BE",
            "refs": [
              {
                "addr": "0x142b6e2be",
                "name": "loc_142B6E2BE"
              }
            ]
          },
          {
            "addr": "142b6e29b",
            "instruction": "mov rax, [rcx]"
          },
          {
            "addr": "142b6e29e",
            "instruction": "mov rax, [rax+8]"
          },
          {
            "addr": "142b6e2a2",
            "instruction": "mov rdx, [rbp+510h+Src]"
          },
          {
            "addr": "142b6e2a9",
            "instruction": "mov r8, [rbp+510h+var_98]"
          },
          {
            "addr": "142b6e2b0",
            "instruction": "lea r9, [rbp+510h+var_100]"
          },
          {
            "addr": "142b6e2b7",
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
            "addr": "142b6e2bd",
            "instruction": "nop"
          },
          {
            "addr": "142b6e2be",
            "instruction": "mov rax, [r15+130h]",
            "label": "loc_142B6E2BE"
          },
          {
            "addr": "142b6e2c5",
            "instruction": "test rax, rax"
          },
          {
            "addr": "142b6e2c8",
            "instruction": "jz short loc_142B6E323",
            "refs": [
              {
                "addr": "0x142b6e323",
                "name": "loc_142B6E323"
              }
            ]
          },
          {
            "addr": "142b6e2ca",
            "instruction": "cmp byte ptr [rax], 1"
          },
          {
            "addr": "142b6e2cd",
            "instruction": "jnz short loc_142B6E323",
            "refs": [
              {
                "addr": "0x142b6e323",
                "name": "loc_142B6E323"
              }
            ]
          },
          {
            "addr": "142b6e2cf",
            "instruction": "mov rcx, [rbp+510h+var_350]"
          },
          {
            "addr": "142b6e2d6",
            "instruction": "mov rdx, [rbp+510h+var_308]"
          },
          {
            "addr": "142b6e2dd",
            "instruction": "cmp rdx, rcx"
          },
          {
            "addr": "142b6e2e0",
            "instruction": "cmovb rcx, rdx"
          },
          {
            "addr": "142b6e2e4",
            "instruction": "mov [rbp+510h+var_348], rcx"
          },
          {
            "addr": "142b6e2eb",
            "instruction": "cmp byte ptr [rax], 0"
          },
          {
            "addr": "142b6e2ee",
            "instruction": "jnz short loc_142B6E2FD",
            "refs": [
              {
                "addr": "0x142b6e2fd",
                "name": "loc_142B6E2FD"
              }
            ]
          },
          {
            "addr": "142b6e2f0",
            "instruction": "mov rax, cs:qword_1539C6278",
            "refs": [
              {
                "addr": "0x1539c6278",
                "name": "qword_1539C6278"
              }
            ]
          },
          {
            "addr": "142b6e2f7",
            "instruction": "mov dword ptr [rax], 0DEADC0DEh"
          },
          {
            "addr": "142b6e2fd",
            "instruction": "mov rcx, [r15+140h]",
            "label": "loc_142B6E2FD"
          },
          {
            "addr": "142b6e304",
            "instruction": "mov r8, [rbp+510h+var_100]"
          },
          {
            "addr": "142b6e30b",
            "instruction": "mov rax, [rcx]"
          },
          {
            "addr": "142b6e30e",
            "instruction": "mov rax, [rax+10h]"
          },
          {
            "addr": "142b6e312",
            "instruction": "mov rdx, [rbp+510h+Src]"
          },
          {
            "addr": "142b6e319",
            "instruction": "mov r9d, edi"
          },
          {
            "addr": "142b6e31c",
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
            "addr": "142b6e322",
            "instruction": "nop"
          },
          {
            "addr": "142b6e323",
            "instruction": "lea rsi, stru_1539D87D0",
            "label": "loc_142B6E323",
            "refs": [
              {
                "addr": "0x1539d87d0",
                "name": "stru_1539D87D0"
              }
            ]
          },
          {
            "addr": "142b6e32a",
            "instruction": "mov rcx, rsi; SRWLock",
            "comments": [
              "SRWLock"
            ]
          },
          {
            "addr": "142b6e32d",
            "instruction": "call AcquireSRWLockShared",
            "refs": [
              {
                "addr": "0x1500c3e08",
                "name": "AcquireSRWLockShared"
              }
            ]
          },
          {
            "addr": "142b6e332",
            "instruction": "lock inc cs:qword_1539D8830",
            "refs": [
              {
                "addr": "0x1539d8830",
                "name": "qword_1539D8830"
              }
            ]
          },
          {
            "addr": "142b6e33a",
            "instruction": "mov rcx, rsi; SRWLock",
            "comments": [
              "SRWLock"
            ]
          },
          {
            "addr": "142b6e33d",
            "instruction": "call ReleaseSRWLockShared",
            "refs": [
              {
                "addr": "0x1500c3e2c",
                "name": "ReleaseSRWLockShared"
              }
            ]
          },
          {
            "addr": "142b6e342",
            "instruction": "mov rax, qword ptr cs:xmmword_1539D8838",
            "refs": [
              {
                "addr": "0x1539d8838",
                "name": "xmmword_1539D8838"
              }
            ]
          },
          {
            "addr": "142b6e349",
            "instruction": "test rax, rax"
          },
          {
            "addr": "142b6e34c",
            "instruction": "jz short loc_142B6E37A",
            "refs": [
              {
                "addr": "0x142b6e37a",
                "name": "loc_142B6E37A"
              }
            ]
          },
          {
            "addr": "142b6e34e",
            "instruction": "cmp byte ptr [rax], 1"
          },
          {
            "addr": "142b6e351",
            "instruction": "jnz short loc_142B6E37A",
            "refs": [
              {
                "addr": "0x142b6e37a",
                "name": "loc_142B6E37A"
              }
            ]
          },
          {
            "addr": "142b6e353",
            "instruction": "mov rcx, qword ptr cs:xmmword_1539D8838+8"
          },
          {
            "addr": "142b6e35a",
            "instruction": "test rcx, rcx"
          },
          {
            "addr": "142b6e35d",
            "instruction": "jz loc_142B6E59B",
            "refs": [
              {
                "addr": "0x142b6e59b",
                "name": "loc_142B6E59B"
              }
            ]
          },
          {
            "addr": "142b6e363",
            "instruction": "lock inc dword ptr [rcx+8]"
          },
          {
            "addr": "142b6e367",
            "instruction": "mov rax, qword ptr cs:xmmword_1539D8838",
            "refs": [
              {
                "addr": "0x1539d8838",
                "name": "xmmword_1539D8838"
              }
            ]
          },
          {
            "addr": "142b6e36e",
            "instruction": "mov r12, qword ptr cs:xmmword_1539D8838+8"
          },
          {
            "addr": "142b6e375",
            "instruction": "jmp loc_142B6E59E",
            "refs": [
              {
                "addr": "0x142b6e59e",
                "name": "loc_142B6E59E"
              }
            ]
          },
          {
            "addr": "142b6e37a",
            "instruction": "mov [rbp+510h+SRWLock], 0",
            "label": "loc_142B6E37A"
          },
          {
            "addr": "142b6e385",
            "instruction": "mov byte ptr [rbp+510h+SRWLock+8], 0"
          },
          {
            "addr": "142b6e38c",
            "instruction": "mov rcx, rsi; SRWLock",
            "comments": [
              "SRWLock"
            ]
          },
          {
            "addr": "142b6e38f",
            "instruction": "call sub_140BA4320",
            "refs": [
              {
                "addr": "0x140ba4320",
                "name": "sub_140BA4320"
              }
            ]
          },
          {
            "addr": "142b6e394",
            "instruction": "cmp byte ptr [rbp+510h+SRWLock+8], 1",
            "label": "loc_142B6E394"
          },
          {
            "addr": "142b6e39b",
            "instruction": "jnz short loc_142B6E3A9",
            "refs": [
              {
                "addr": "0x142b6e3a9",
                "name": "loc_142B6E3A9"
              }
            ]
          },
          {
            "addr": "142b6e39d",
            "instruction": "mov rcx, [rbp+510h+SRWLock]; SRWLock",
            "comments": [
              "SRWLock"
            ]
          },
          {
            "addr": "142b6e3a4",
            "instruction": "call sub_140BA4320",
            "refs": [
              {
                "addr": "0x140ba4320",
                "name": "sub_140BA4320"
              }
            ]
          },
          {
            "addr": "142b6e3a9",
            "instruction": "mov esi, 3",
            "label": "loc_142B6E3A9"
          },
          {
            "addr": "142b6e3ae",
            "instruction": "mov rax, [rbp+510h+Src]"
          },
          {
            "addr": "142b6e3b5",
            "instruction": "cmp byte ptr [rax+199h], 0"
          },
          {
            "addr": "142b6e3bc",
            "instruction": "lea r13, [rbp+510h+var_128]"
          },
          {
            "addr": "142b6e3c3",
            "instruction": "jz loc_142B6E947",
            "refs": [
              {
                "addr": "0x142b6e947",
                "name": "loc_142B6E947"
              }
            ]
          },
          {
            "addr": "142b6e3c9",
            "instruction": "test [rbp+510h+var_2B0], 1",
            "label": "loc_142B6E3C9"
          },
          {
            "addr": "142b6e3d0",
            "instruction": "jz loc_142B6EA46",
            "refs": [
              {
                "addr": "0x142b6ea46",
                "name": "loc_142B6EA46"
              }
            ]
          },
          {
            "addr": "142b6e3d6",
            "instruction": "jmp loc_142B6EAEE",
            "refs": [
              {
                "addr": "0x142b6eaee",
                "name": "loc_142B6EAEE"
              }
            ]
          },
          {
            "addr": "142b6e3db",
            "instruction": "movdqa xmm0, [rbp+510h+var_2F0]",
            "label": "loc_142B6E3DB"
          },
          {
            "addr": "142b6e3e3",
            "instruction": "movdqa xmmword ptr [rbp+510h+SRWLock], xmm0"
          },
          {
            "addr": "142b6e3eb",
            "instruction": "lea rcx, [rbp+510h+var_210]"
          },
          {
            "addr": "142b6e3f2",
            "instruction": "movups xmmword ptr [rcx], xmm6"
          },
          {
            "addr": "142b6e3f5",
            "instruction": "mov qword ptr [rcx+10h], 0"
          },
          {
            "addr": "142b6e3fd",
            "instruction": "mov rdx, qword ptr [rbp+510h+var_2E0+8]"
          },
          {
            "addr": "142b6e404",
            "instruction": "sub rdx, qword ptr [rbp+510h+var_2E0]"
          },
          {
            "addr": "142b6e40b",
            "instruction": "sar rdx, 3"
          },
          {
            "addr": "142b6e40f",
            "instruction": "mov rax, 2E8BA2E8BA2E8BA3h"
          },
          {
            "addr": "142b6e419",
            "instruction": "imul rdx, rax"
          },
          {
            "addr": "142b6e41d",
            "instruction": "lea r8, [rbp+510h+var_2E0]"
          },
          {
            "addr": "142b6e424",
            "instruction": "lea r9, [rbp+510h+var_2E0+8]"
          },
          {
            "addr": "142b6e42b",
            "instruction": "call sub_1408E00A0",
            "refs": [
              {
                "addr": "0x1408e00a0",
                "name": "sub_1408E00A0"
              }
            ]
          },
          {
            "addr": "142b6e430",
            "instruction": "nop"
          },
          {
            "addr": "142b6e431",
            "instruction": "movups xmmword ptr [r14], xmm6"
          },
          {
            "addr": "142b6e435",
            "instruction": "mov qword ptr [r14+10h], 0"
          },
          {
            "addr": "142b6e43d",
            "instruction": "mov rdx, qword ptr [rbp+510h+var_2C0]"
          },
          {
            "addr": "142b6e444",
            "instruction": "sub rdx, [rbp+510h+var_2C8]"
          },
          {
            "addr": "142b6e44b",
            "instruction": "sar rdx, 6"
          },
          {
            "addr": "142b6e44f",
            "instruction": "mov rcx, r14",
            "label": "loc_142B6E44F"
          },
          {
            "addr": "142b6e452",
            "instruction": "mov r8, rsi"
          },
          {
            "addr": "142b6e455",
            "instruction": "lea r9, [rbp+510h+var_2C0]"
          },
          {
            "addr": "142b6e45c",
            "instruction": "call sub_1408E0460",
            "refs": [
              {
                "addr": "0x1408e0460",
                "name": "sub_1408E0460"
              }
            ]
          },
          {
            "addr": "142b6e461",
            "instruction": "nop"
          },
          {
            "addr": "142b6e462",
            "instruction": "mov rsi, qword ptr [rbp+510h+var_210]",
            "label": "loc_142B6E462"
          },
          {
            "addr": "142b6e469",
            "instruction": "mov rbx, qword ptr [rbp+510h+var_210+8]"
          },
          {
            "addr": "142b6e470",
            "instruction": "movaps [rbp+510h+var_F0], xmm6"
          },
          {
            "addr": "142b6e477",
            "instruction": "mov qword ptr [rbp+510h+var_E0], 0"
          },
          {
            "addr": "142b6e482",
            "instruction": "jmp short loc_142B6E494",
            "refs": [
              {
                "addr": "0x142b6e494",
                "name": "loc_142B6E494"
              }
            ]
          },
          {
            "addr": "142b6e490",
            "instruction": "add rsi, 58h ; 'X'",
            "label": "loc_142B6E490"
          },
          {
            "addr": "142b6e494",
            "instruction": "cmp rsi, rbx",
            "label": "loc_142B6E494"
          },
          {
            "addr": "142b6e497",
            "instruction": "jz short loc_142B6E4B2",
            "refs": [
              {
                "addr": "0x142b6e4b2",
                "name": "loc_142B6E4B2"
              }
            ]
          },
          {
            "addr": "142b6e499",
            "instruction": "cmp byte ptr [rsi+50h], 1"
          },
          {
            "addr": "142b6e49d",
            "instruction": "jnz short loc_142B6E490",
            "refs": [
              {
                "addr": "0x142b6e490",
                "name": "loc_142B6E490"
              }
            ]
          },
          {
            "addr": "142b6e49f",
            "instruction": "lea rdx, [rsi+20h]"
          },
          {
            "addr": "142b6e4a3",
            "instruction": "lea rcx, [rbp+510h+var_F0]",
            "label": "loc_142B6E4A3"
          },
          {
            "addr": "142b6e4aa",
            "instruction": "call sub_140A440A0",
            "refs": [
              {
                "addr": "0x140a440a0",
                "name": "sub_140A440A0"
              }
            ]
          },
          {
            "addr": "142b6e4af",
            "instruction": "nop"
          },
          {
            "addr": "142b6e4b0",
            "instruction": "jmp short loc_142B6E490",
            "refs": [
              {
                "addr": "0x142b6e490",
                "name": "loc_142B6E490"
              }
            ]
          },
          {
            "addr": "142b6e4b2",
            "instruction": "lea rax, aSAllocationFai+2Ch; \"\\n\"",
            "label": "loc_142B6E4B2"
          },
          {
            "addr": "142b6e4b9",
            "instruction": "mov qword ptr [rbp+510h+var_270], rax"
          },
          {
            "addr": "142b6e4c0",
            "instruction": "mov qword ptr [rbp+510h+var_270+8], 1"
          },
          {
            "addr": "142b6e4cb",
            "instruction": "mov rdx, qword ptr [rbp+510h+var_F0]"
          },
          {
            "addr": "142b6e4d2",
            "instruction": "mov r8, qword ptr [rbp+510h+var_F0+8]"
          },
          {
            "addr": "142b6e4d9",
            "instruction": "lea rcx, [rbp+510h+var_150]"
          },
          {
            "addr": "142b6e4e0",
            "instruction": "lea r9, [rbp+510h+var_270]"
          },
          {
            "addr": "142b6e4e7",
            "instruction": "call sub_140F476E0",
            "refs": [
              {
                "addr": "0x140f476e0",
                "name": "sub_140F476E0"
              }
            ]
          },
          {
            "addr": "142b6e4ec",
            "instruction": "nop"
          },
          {
            "addr": "142b6e4ed",
            "instruction": "lea rcx, [rbp+510h+var_F0]"
          },
          {
            "addr": "142b6e4f4",
            "instruction": "call sub_1408AA4F0",
            "refs": [
              {
                "addr": "0x1408aa4f0",
                "name": "sub_1408AA4F0"
              }
            ]
          },
          {
            "addr": "142b6e4f9",
            "instruction": "mov rdx, [rbp+510h+var_98]"
          },
          {
            "addr": "142b6e500",
            "instruction": "mov rax, [rdx]"
          },
          {
            "addr": "142b6e503",
            "instruction": "mov rax, [rax+68h]"
          },
          {
            "addr": "142b6e507",
            "instruction": "mov r10, cs:__guard_dispatch_icall_fptr",
            "refs": [
              {
                "addr": "0x150cc7010",
                "name": "__guard_dispatch_icall_fptr"
              }
            ]
          },
          {
            "addr": "142b6e50e",
            "instruction": "mov byte ptr [rsp+590h+var_560], r12b",
            "label": "loc_142B6E50E"
          },
          {
            "addr": "142b6e513",
            "instruction": "mov rcx, [rbp+510h+Src]"
          },
          {
            "addr": "142b6e51a",
            "instruction": "mov [rsp+590h+var_568], rcx"
          },
          {
            "addr": "142b6e51f",
            "instruction": "lea rcx, [rbp+510h+var_150]"
          },
          {
            "addr": "142b6e526",
            "instruction": "mov [rsp+590h+Reserved], rcx"
          },
          {
            "addr": "142b6e52b",
            "instruction": "mov rcx, rdx"
          },
          {
            "addr": "142b6e52e",
            "instruction": "lea rsi, [rbp+510h+SRWLock]"
          },
          {
            "addr": "142b6e535",
            "instruction": "mov rdx, rsi"
          },
          {
            "addr": "142b6e538",
            "instruction": "mov r8d, [rbp+510h+var_84]"
          },
          {
            "addr": "142b6e53f",
            "instruction": "mov r9d, dword ptr [rbp+510h+var_80]"
          },
          {
            "addr": "142b6e546",
            "instruction": "call r10 ; _guard_dispatch_icall_nop",
            "refs": [
              {
                "addr": "0x1500ca380",
                "name": "_guard_dispatch_icall_nop"
              }
            ]
          },
          {
            "addr": "142b6e549",
            "instruction": "nop"
          },
          {
            "addr": "142b6e54a",
            "instruction": "cmp [rbp+510h+var_72], 1"
          },
          {
            "addr": "142b6e551",
            "instruction": "jnz loc_142B6E841",
            "refs": [
              {
                "addr": "0x142b6e841",
                "name": "loc_142B6E841"
              }
            ]
          },
          {
            "addr": "142b6e557",
            "instruction": "cmp [rbp+510h+var_2B0], 1"
          },
          {
            "addr": "142b6e55e",
            "instruction": "jnz loc_142B6E7CD",
            "refs": [
              {
                "addr": "0x142b6e7cd",
                "name": "loc_142B6E7CD"
              }
            ]
          },
          {
            "addr": "142b6e564",
            "instruction": "mov rax, [rbp+510h+Src]"
          },
          {
            "addr": "142b6e56b",
            "instruction": "mov eax, [rax+0A8h]"
          },
          {
            "addr": "142b6e571",
            "instruction": "test eax, eax"
          },
          {
            "addr": "142b6e573",
            "instruction": "jz loc_142B6E688",
            "refs": [
              {
                "addr": "0x142b6e688",
                "name": "loc_142B6E688"
              }
            ]
          },
          {
            "addr": "142b6e579",
            "instruction": "cmp eax, 3"
          },
          {
            "addr": "142b6e57c",
            "instruction": "jnz loc_142B6E69E",
            "refs": [
              {
                "addr": "0x142b6e69e",
                "name": "loc_142B6E69E"
              }
            ]
          },
          {
            "addr": "142b6e582",
            "instruction": "mov rcx, [rbp+510h+Src]"
          },
          {
            "addr": "142b6e589",
            "instruction": "lea rdx, [rbp+510h+var_270]"
          },
          {
            "addr": "142b6e590",
            "instruction": "call sub_14296A6A0",
            "refs": [
              {
                "addr": "0x14296a6a0",
                "name": "sub_14296A6A0"
              }
            ]
          },
          {
            "addr": "142b6e595",
            "instruction": "nop"
          },
          {
            "addr": "142b6e596",
            "instruction": "jmp loc_142B6E6BB",
            "refs": [
              {
                "addr": "0x142b6e6bb",
                "name": "loc_142B6E6BB"
              }
            ]
          },
          {
            "addr": "142b6e59b",
            "instruction": "xor r12d, r12d",
            "label": "loc_142B6E59B"
          },
          {
            "addr": "142b6e59e",
            "instruction": "mov rcx, cs:qword_1539D8848",
            "label": "loc_142B6E59E",
            "refs": [
              {
                "addr": "0x1539d8848",
                "name": "qword_1539D8848"
              }
            ]
          },
          {
            "addr": "142b6e5a5",
            "instruction": "mov [rbp+510h+SRWLock], rsi"
          },
          {
            "addr": "142b6e5ac",
            "instruction": "mov byte ptr [rbp+510h+SRWLock+8], 1"
          },
          {
            "addr": "142b6e5b3",
            "instruction": "mov qword ptr [rbp+510h+var_210], rax"
          },
          {
            "addr": "142b6e5ba",
            "instruction": "mov qword ptr [rbp+510h+var_210+8], r12"
          },
          {
            "addr": "142b6e5c1",
            "instruction": "mov qword ptr [rbp+510h+var_200], rcx"
          },
          {
            "addr": "142b6e5c8",
            "instruction": "test rax, rax"
          },
          {
            "addr": "142b6e5cb",
            "instruction": "jz short loc_142B6E5F1",
            "refs": [
              {
                "addr": "0x142b6e5f1",
                "name": "loc_142B6E5F1"
              }
            ]
          },
          {
            "addr": "142b6e5cd",
            "instruction": "cmp byte ptr [rax], 1"
          },
          {
            "addr": "142b6e5d0",
            "instruction": "jnz short loc_142B6E5F1",
            "refs": [
              {
                "addr": "0x142b6e5f1",
                "name": "loc_142B6E5F1"
              }
            ]
          },
          {
            "addr": "142b6e5d2",
            "instruction": "mov rax, [rcx]"
          },
          {
            "addr": "142b6e5d5",
            "instruction": "mov rax, [rax+10h]"
          },
          {
            "addr": "142b6e5d9",
            "instruction": "mov r8, [rbp+510h+var_100]"
          },
          {
            "addr": "142b6e5e0",
            "instruction": "mov rdx, [rbp+510h+Src]",
            "label": "loc_142B6E5E0"
          },
          {
            "addr": "142b6e5e7",
            "instruction": "mov r9d, edi"
          },
          {
            "addr": "142b6e5ea",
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
            "addr": "142b6e5f0",
            "instruction": "nop"
          },
          {
            "addr": "142b6e5f1",
            "instruction": "lea rax, [rbp+510h+var_210]",
            "label": "loc_142B6E5F1"
          },
          {
            "addr": "142b6e5f8",
            "instruction": "movups xmmword ptr [rax], xmm6"
          },
          {
            "addr": "142b6e5fb",
            "instruction": "test r12, r12"
          },
          {
            "addr": "142b6e5fe",
            "instruction": "jz loc_142B6E394",
            "refs": [
              {
                "addr": "0x142b6e394",
                "name": "loc_142B6E394"
              }
            ]
          },
          {
            "addr": "142b6e604",
            "instruction": "lock dec dword ptr [r12+8]"
          },
          {
            "addr": "142b6e60a",
            "instruction": "jnz short loc_142B6E635",
            "refs": [
              {
                "addr": "0x142b6e635",
                "name": "loc_142B6E635"
              }
            ]
          },
          {
            "addr": "142b6e60c",
            "instruction": "mov rax, [r12]"
          },
          {
            "addr": "142b6e610",
            "instruction": "mov rax, [rax]"
          },
          {
            "addr": "142b6e613",
            "instruction": "mov rcx, r12"
          },
          {
            "addr": "142b6e616",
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
            "addr": "142b6e61c",
            "instruction": "lock dec dword ptr [r12+0Ch]"
          },
          {
            "addr": "142b6e622",
            "instruction": "jnz short loc_142B6E635",
            "refs": [
              {
                "addr": "0x142b6e635",
                "name": "loc_142B6E635"
              }
            ]
          },
          {
            "addr": "142b6e624",
            "instruction": "mov rax, [r12]"
          },
          {
            "addr": "142b6e628",
            "instruction": "mov rax, [rax+8]"
          },
          {
            "addr": "142b6e62c",
            "instruction": "mov rcx, r12"
          },
          {
            "addr": "142b6e62f",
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
            "addr": "142b6e635",
            "instruction": "mov rdi, qword ptr [rbp+510h+var_210+8]",
            "label": "loc_142B6E635"
          },
          {
            "addr": "142b6e63c",
            "instruction": "mov qword ptr [rbp+510h+var_200], 0"
          },
          {
            "addr": "142b6e647",
            "instruction": "test rdi, rdi"
          },
          {
            "addr": "142b6e64a",
            "instruction": "jz loc_142B6E394",
            "refs": [
              {
                "addr": "0x142b6e394",
                "name": "loc_142B6E394"
              }
            ]
          },
          {
            "addr": "142b6e650",
            "instruction": "lock dec dword ptr [rdi+8]"
          },
          {
            "addr": "142b6e654",
            "instruction": "jnz loc_142B6E394",
            "refs": [
              {
                "addr": "0x142b6e394",
                "name": "loc_142B6E394"
              }
            ]
          },
          {
            "addr": "142b6e65a",
            "instruction": "mov rax, [rdi]"
          }
        ],
        "stack_frame": [
          {
            "name": "var_5E8",
            "offset": "0x150",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_580",
            "offset": "0x1b8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "Reserved",
            "offset": "0x1c8",
            "size": "0x8",
            "type": "uintptr_t"
          },
          {
            "name": "var_568",
            "offset": "0x1d0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_560",
            "offset": "0x1d8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_558",
            "offset": "0x1e0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_550",
            "offset": "0x1e8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_548",
            "offset": "0x1f0",
            "size": "0x4",
            "type": "_DWORD"
          },
          {
            "name": "var_540",
            "offset": "0x1f8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_538",
            "offset": "0x200",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_530",
            "offset": "0x208",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_528",
            "offset": "0x210",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_516",
            "offset": "0x222",
            "size": "0x2",
            "type": "_WORD"
          },
          {
            "name": "var_514",
            "offset": "0x224",
            "size": "0x4",
            "type": "_DWORD"
          },
          {
            "name": "var_510",
            "offset": "0x228",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_498",
            "offset": "0x2a0",
            "size": "0x4",
            "type": "_DWORD"
          },
          {
            "name": "var_490",
            "offset": "0x2a8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_488",
            "offset": "0x2b0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_480",
            "offset": "0x2b8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_470",
            "offset": "0x2c8",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_468",
            "offset": "0x2d0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_460",
            "offset": "0x2d8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_458",
            "offset": "0x2e0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_450",
            "offset": "0x2e8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_448",
            "offset": "0x2f0",
            "size": "0x4",
            "type": "_DWORD"
          },
          {
            "name": "var_440",
            "offset": "0x2f8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_438",
            "offset": "0x300",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_430",
            "offset": "0x308",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_428",
            "offset": "0x310",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_420",
            "offset": "0x318",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_418",
            "offset": "0x320",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_410",
            "offset": "0x328",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_400",
            "offset": "0x338",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_3F0",
            "offset": "0x348",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_3E0",
            "offset": "0x358",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_3D0",
            "offset": "0x368",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_3C8",
            "offset": "0x370",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_3C0",
            "offset": "0x378",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_3B8",
            "offset": "0x380",
            "size": "0x18",
            "type": "char[24]"
          },
          {
            "name": "var_3A0",
            "offset": "0x398",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_398",
            "offset": "0x3a0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_390",
            "offset": "0x3a8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_388",
            "offset": "0x3b0",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_380",
            "offset": "0x3b8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_378",
            "offset": "0x3c0",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_368",
            "offset": "0x3d0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_360",
            "offset": "0x3d8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_358",
            "offset": "0x3e0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_350",
            "offset": "0x3e8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_348",
            "offset": "0x3f0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_340",
            "offset": "0x3f8",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_338",
            "offset": "0x400",
            "size": "0x8",
            "type": "char[8]"
          },
          {
            "name": "var_330",
            "offset": "0x408",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_320",
            "offset": "0x418",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_318",
            "offset": "0x420",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_310",
            "offset": "0x428",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_308",
            "offset": "0x430",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_300",
            "offset": "0x438",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2F8",
            "offset": "0x440",
            "size": "0x8",
            "type": "_Mtx_t"
          },
          {
            "name": "var_2F0",
            "offset": "0x448",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_2E0",
            "offset": "0x458",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_2C8",
            "offset": "0x470",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2C0",
            "offset": "0x478",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_2B0",
            "offset": "0x488",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_2A8",
            "offset": "0x490",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2A0",
            "offset": "0x498",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_298",
            "offset": "0x4a0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_290",
            "offset": "0x4a8",
            "size": "0x10",
            "type": "void *[2]"
          },
          {
            "name": "var_280",
            "offset": "0x4b8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_270",
            "offset": "0x4c8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_260",
            "offset": "0x4d8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_250",
            "offset": "0x4e8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_240",
            "offset": "0x4f8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_230",
            "offset": "0x508",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "SRWLock",
            "offset": "0x518",
            "size": "0x10",
            "type": "PSRWLOCK[2]"
          },
          {
            "name": "var_210",
            "offset": "0x528",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_200",
            "offset": "0x538",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_1F0",
            "offset": "0x548",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_1E0",
            "offset": "0x558",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_1D0",
            "offset": "0x568",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_170",
            "offset": "0x5c8",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_168",
            "offset": "0x5d0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_160",
            "offset": "0x5d8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_150",
            "offset": "0x5e8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_140",
            "offset": "0x5f8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_128",
            "offset": "0x610",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_120",
            "offset": "0x618",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_110",
            "offset": "0x628",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_108",
            "offset": "0x630",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_100",
            "offset": "0x638",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_F8",
            "offset": "0x640",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_F0",
            "offset": "0x648",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_E0",
            "offset": "0x658",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_D0",
            "offset": "0x668",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_C0",
            "offset": "0x678",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_B0",
            "offset": "0x688",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_9C",
            "offset": "0x69c",
            "size": "0x4",
            "type": "_DWORD"
          },
          {
            "name": "var_98",
            "offset": "0x6a0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_90",
            "offset": "0x6a8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_84",
            "offset": "0x6b4",
            "size": "0x4",
            "type": "_DWORD"
          },
          {
            "name": "var_80",
            "offset": "0x6b8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_72",
            "offset": "0x6c6",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_71",
            "offset": "0x6c7",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "Src",
            "offset": "0x6c8",
            "size": "0x8",
            "type": "void *"
          },
          {
            "name": "var_61",
            "offset": "0x6d7",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_60",
            "offset": "0x6d8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_50",
            "offset": "0x6e8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "__saved_registers",
            "offset": "0x738",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "__return_address",
            "offset": "0x740",
            "size": "0x8",
            "type": "_UNKNOWN *"
          },
          {
            "name": "arg_8",
            "offset": "0x750",
            "size": "0x8",
            "type": "_QWORD"
          }
        ],
        "return_type": "int",
        "arguments": [
          {
            "name": "arg0",
            "type": "__int64 *"
          },
          {
            "name": "arg1",
            "type": "__m128i *"
          }
        ]
      },
      "instruction_count": 300,
      "total_instructions": null,
      "cursor": {
        "next": 1500
      }
    },
    {
      "addr": "0x142B6C910",
      "asm": {
        "name": "sub_142B6C910",
        "start_ea": "0x142b6c910",
        "segment": ".text",
        "lines": [
          {
            "addr": "142b6e65d",
            "instruction": "mov rax, [rax]"
          },
          {
            "addr": "142b6e660",
            "instruction": "mov rcx, rdi"
          },
          {
            "addr": "142b6e663",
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
            "addr": "142b6e669",
            "instruction": "lock dec dword ptr [rdi+0Ch]"
          },
          {
            "addr": "142b6e66d",
            "instruction": "jnz loc_142B6E394",
            "refs": [
              {
                "addr": "0x142b6e394",
                "name": "loc_142B6E394"
              }
            ]
          },
          {
            "addr": "142b6e673",
            "instruction": "mov rax, [rdi]"
          },
          {
            "addr": "142b6e676",
            "instruction": "mov rax, [rax+8]"
          },
          {
            "addr": "142b6e67a",
            "instruction": "mov rcx, rdi"
          },
          {
            "addr": "142b6e67d",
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
            "addr": "142b6e683",
            "instruction": "jmp loc_142B6E394",
            "refs": [
              {
                "addr": "0x142b6e394",
                "name": "loc_142B6E394"
              }
            ]
          },
          {
            "addr": "142b6e688",
            "instruction": "mov rcx, [rbp+510h+var_300]",
            "label": "loc_142B6E688"
          },
          {
            "addr": "142b6e68f",
            "instruction": "lea rdx, [rbp+510h+var_270]"
          },
          {
            "addr": "142b6e696",
            "instruction": "call sub_142D41600",
            "refs": [
              {
                "addr": "0x142d41600",
                "name": "sub_142D41600"
              }
            ]
          },
          {
            "addr": "142b6e69b",
            "instruction": "nop"
          },
          {
            "addr": "142b6e69c",
            "instruction": "jmp short loc_142B6E6BB",
            "label": "loc_142B6E69C",
            "refs": [
              {
                "addr": "0x142b6e6bb",
                "name": "loc_142B6E6BB"
              }
            ]
          },
          {
            "addr": "142b6e69e",
            "instruction": "movaps [rbp+510h+var_270], xmm6",
            "label": "loc_142B6E69E"
          },
          {
            "addr": "142b6e6a5",
            "instruction": "mov qword ptr [rbp+510h+var_260], 0"
          },
          {
            "addr": "142b6e6b0",
            "instruction": "mov qword ptr [rbp+510h+var_260+8], 0Fh"
          },
          {
            "addr": "142b6e6bb",
            "instruction": "mov eax, dword ptr [rbp+510h+var_80]",
            "label": "loc_142B6E6BB"
          },
          {
            "addr": "142b6e6c1",
            "instruction": "mov dword ptr [rbp+510h+var_F0], eax"
          },
          {
            "addr": "142b6e6c7",
            "instruction": "mov rax, qword ptr [rbp+510h+var_260]"
          },
          {
            "addr": "142b6e6ce",
            "instruction": "cmp qword ptr [rbp+510h+var_260+8], 10h"
          },
          {
            "addr": "142b6e6d6",
            "instruction": "lea rcx, [rbp+510h+var_270]"
          },
          {
            "addr": "142b6e6dd",
            "instruction": "jb short loc_142B6E6E6",
            "refs": [
              {
                "addr": "0x142b6e6e6",
                "name": "loc_142B6E6E6"
              }
            ]
          },
          {
            "addr": "142b6e6df",
            "instruction": "mov rcx, qword ptr [rbp+510h+var_270]"
          },
          {
            "addr": "142b6e6e6",
            "instruction": "mov qword ptr [rbp+510h+var_E0], rcx",
            "label": "loc_142B6E6E6"
          },
          {
            "addr": "142b6e6ed",
            "instruction": "mov qword ptr [rbp+510h+var_E0+8], rax"
          },
          {
            "addr": "142b6e6f4",
            "instruction": "mov qword ptr [rbp+510h+var_410], 0D1h"
          },
          {
            "addr": "142b6e6ff",
            "instruction": "lea rax, [rbp+510h+var_F0]"
          },
          {
            "addr": "142b6e706",
            "instruction": "mov qword ptr [rbp+510h+var_410+8], rax"
          },
          {
            "addr": "142b6e70d",
            "instruction": "lea rax, aPacketLimitVio; \"Packet Limit Violation on packet id {:d\"...",
            "refs": [
              {
                "addr": "0x1507dd563",
                "name": "aPacketLimitVio",
                "string": "Packet Limit Violation on packet id {:d} for connection {}"
              }
            ]
          },
          {
            "addr": "142b6e714",
            "instruction": "mov [rbp+510h+var_3C8], rax"
          },
          {
            "addr": "142b6e71b",
            "instruction": "mov [rbp+510h+var_3C0], 3Ah ; ':'"
          },
          {
            "addr": "142b6e726",
            "instruction": "lea rax, aNetworksystemS; \"NetworkSystem::_sortAndPacketizeEvents\"",
            "refs": [
              {
                "addr": "0x15081fa5c",
                "name": "aNetworksystemS",
                "string": "NetworkSystem::_sortAndPacketizeEvents"
              }
            ]
          },
          {
            "addr": "142b6e72d",
            "instruction": "mov [rbp+510h+var_440], rax"
          },
          {
            "addr": "142b6e734",
            "instruction": "mov [rbp+510h+var_438], 26h ; '&'"
          },
          {
            "addr": "142b6e73f",
            "instruction": "lea rax, [rbp+510h+var_410]"
          },
          {
            "addr": "142b6e746",
            "instruction": "mov [rsp+590h+var_550], rax"
          },
          {
            "addr": "142b6e74b",
            "instruction": "lea rax, [rbp+510h+var_3C8]"
          },
          {
            "addr": "142b6e752",
            "instruction": "mov [rsp+590h+var_558], rax"
          },
          {
            "addr": "142b6e757",
            "instruction": "lea rax, [rbp+510h+var_440]"
          },
          {
            "addr": "142b6e75e",
            "instruction": "mov [rsp+590h+var_568], rax"
          },
          {
            "addr": "142b6e763",
            "instruction": "mov dword ptr [rsp+590h+var_560], 1E1h"
          },
          {
            "addr": "142b6e76b",
            "instruction": "mov dword ptr [rsp+590h+Reserved], 8"
          },
          {
            "addr": "142b6e773",
            "instruction": "xor ecx, ecx"
          },
          {
            "addr": "142b6e775",
            "instruction": "mov edx, 1"
          },
          {
            "addr": "142b6e77a",
            "instruction": "xor r8d, r8d"
          },
          {
            "addr": "142b6e77d",
            "instruction": "mov r9d, 6"
          },
          {
            "addr": "142b6e783",
            "instruction": "call sub_140D044C0",
            "refs": [
              {
                "addr": "0x140d044c0",
                "name": "sub_140D044C0"
              }
            ]
          },
          {
            "addr": "142b6e788",
            "instruction": "mov rax, qword ptr [rbp+510h+var_260+8]"
          },
          {
            "addr": "142b6e78f",
            "instruction": "cmp rax, 10h"
          },
          {
            "addr": "142b6e793",
            "instruction": "jb short loc_142B6E7CD",
            "refs": [
              {
                "addr": "0x142b6e7cd",
                "name": "loc_142B6E7CD"
              }
            ]
          },
          {
            "addr": "142b6e795",
            "instruction": "mov rcx, qword ptr [rbp+510h+var_270]"
          },
          {
            "addr": "142b6e79c",
            "instruction": "lea rdx, [rax+1]"
          },
          {
            "addr": "142b6e7a0",
            "instruction": "cmp rdx, 1000h"
          },
          {
            "addr": "142b6e7a7",
            "instruction": "jb short loc_142B6E7C8",
            "refs": [
              {
                "addr": "0x142b6e7c8",
                "name": "loc_142B6E7C8"
              }
            ]
          },
          {
            "addr": "142b6e7a9",
            "instruction": "mov r8, [rcx-8]"
          },
          {
            "addr": "142b6e7ad",
            "instruction": "add rcx, 0FFFFFFFFFFFFFFF8h"
          },
          {
            "addr": "142b6e7b1",
            "instruction": "sub rcx, r8"
          },
          {
            "addr": "142b6e7b4",
            "instruction": "cmp rcx, 20h ; ' '"
          },
          {
            "addr": "142b6e7b8",
            "instruction": "jnb loc_142B6F239",
            "refs": [
              {
                "addr": "0x142b6f239",
                "name": "loc_142B6F239"
              }
            ]
          },
          {
            "addr": "142b6e7be",
            "instruction": "add rax, 28h ; '('"
          },
          {
            "addr": "142b6e7c2",
            "instruction": "mov rdx, rax"
          },
          {
            "addr": "142b6e7c5",
            "instruction": "mov rcx, r8"
          },
          {
            "addr": "142b6e7c8",
            "instruction": "call sub_1500BAE10",
            "label": "loc_142B6E7C8",
            "refs": [
              {
                "addr": "0x1500bae10",
                "name": "sub_1500BAE10"
              }
            ]
          },
          {
            "addr": "142b6e7cd",
            "instruction": "mov rdx, [rbp+510h+var_98]",
            "label": "loc_142B6E7CD"
          },
          {
            "addr": "142b6e7d4",
            "instruction": "mov rax, [rdx]"
          },
          {
            "addr": "142b6e7d7",
            "instruction": "mov rax, [rax+60h]"
          },
          {
            "addr": "142b6e7db",
            "instruction": "mov r10, cs:__guard_dispatch_icall_fptr",
            "refs": [
              {
                "addr": "0x150cc7010",
                "name": "__guard_dispatch_icall_fptr"
              }
            ]
          },
          {
            "addr": "142b6e7e2",
            "instruction": "mov [rsp+590h+var_548], edi",
            "label": "loc_142B6E7E2"
          },
          {
            "addr": "142b6e7e6",
            "instruction": "mov ecx, [rbp+510h+var_9C]"
          },
          {
            "addr": "142b6e7ec",
            "instruction": "mov byte ptr [rsp+590h+var_550], cl"
          },
          {
            "addr": "142b6e7f0",
            "instruction": "mov byte ptr [rsp+590h+var_558], r12b"
          },
          {
            "addr": "142b6e7f5",
            "instruction": "mov rcx, [rbp+510h+Src]"
          },
          {
            "addr": "142b6e7fc",
            "instruction": "mov [rsp+590h+var_560], rcx"
          },
          {
            "addr": "142b6e801",
            "instruction": "lea rcx, [rbp+510h+var_150]"
          },
          {
            "addr": "142b6e808",
            "instruction": "mov [rsp+590h+var_568], rcx"
          },
          {
            "addr": "142b6e80d",
            "instruction": "mov ecx, dword ptr [rbp+510h+var_80]"
          },
          {
            "addr": "142b6e813",
            "instruction": "mov dword ptr [rsp+590h+Reserved], ecx"
          },
          {
            "addr": "142b6e817",
            "instruction": "mov rcx, rdx"
          },
          {
            "addr": "142b6e81a",
            "instruction": "lea rdx, [rbp+510h+var_160]"
          },
          {
            "addr": "142b6e821",
            "instruction": "mov r8, rsi"
          },
          {
            "addr": "142b6e824",
            "instruction": "mov r9d, [rbp+510h+var_84]"
          },
          {
            "addr": "142b6e82b",
            "instruction": "call r10 ; _guard_dispatch_icall_nop",
            "refs": [
              {
                "addr": "0x1500ca380",
                "name": "_guard_dispatch_icall_nop"
              }
            ]
          },
          {
            "addr": "142b6e82e",
            "instruction": "nop"
          },
          {
            "addr": "142b6e82f",
            "instruction": "cmp [rbp+510h+var_84], 3",
            "label": "loc_142B6E82F"
          },
          {
            "addr": "142b6e836",
            "instruction": "jnz short loc_142B6E841",
            "refs": [
              {
                "addr": "0x142b6e841",
                "name": "loc_142B6E841"
              }
            ]
          },
          {
            "addr": "142b6e838",
            "instruction": "mov esi, 3"
          },
          {
            "addr": "142b6e83d",
            "instruction": "xor ebx, ebx"
          },
          {
            "addr": "142b6e83f",
            "instruction": "jmp short loc_142B6E845",
            "refs": [
              {
                "addr": "0x142b6e845",
                "name": "loc_142B6E845"
              }
            ]
          },
          {
            "addr": "142b6e841",
            "instruction": "xor esi, esi",
            "label": "loc_142B6E841"
          },
          {
            "addr": "142b6e843",
            "instruction": "mov bl, 1"
          },
          {
            "addr": "142b6e845",
            "instruction": "mov rax, qword ptr [rbp+510h+var_140+8]",
            "label": "loc_142B6E845"
          },
          {
            "addr": "142b6e84c",
            "instruction": "cmp rax, 10h"
          },
          {
            "addr": "142b6e850",
            "instruction": "lea r13, [rbp+510h+var_128]"
          },
          {
            "addr": "142b6e857",
            "instruction": "jb short loc_142B6E891",
            "refs": [
              {
                "addr": "0x142b6e891",
                "name": "loc_142B6E891"
              }
            ]
          },
          {
            "addr": "142b6e859",
            "instruction": "mov rcx, qword ptr [rbp+510h+var_150]"
          },
          {
            "addr": "142b6e860",
            "instruction": "lea rdx, [rax+1]"
          },
          {
            "addr": "142b6e864",
            "instruction": "cmp rdx, 1000h"
          },
          {
            "addr": "142b6e86b",
            "instruction": "jb short loc_142B6E88C",
            "refs": [
              {
                "addr": "0x142b6e88c",
                "name": "loc_142B6E88C"
              }
            ]
          },
          {
            "addr": "142b6e86d",
            "instruction": "mov r8, [rcx-8]"
          },
          {
            "addr": "142b6e871",
            "instruction": "add rcx, 0FFFFFFFFFFFFFFF8h"
          },
          {
            "addr": "142b6e875",
            "instruction": "sub rcx, r8"
          },
          {
            "addr": "142b6e878",
            "instruction": "cmp rcx, 20h ; ' '"
          },
          {
            "addr": "142b6e87c",
            "instruction": "jnb loc_142B6F239",
            "refs": [
              {
                "addr": "0x142b6f239",
                "name": "loc_142B6F239"
              }
            ]
          },
          {
            "addr": "142b6e882",
            "instruction": "add rax, 28h ; '('"
          },
          {
            "addr": "142b6e886",
            "instruction": "mov rdx, rax"
          },
          {
            "addr": "142b6e889",
            "instruction": "mov rcx, r8"
          },
          {
            "addr": "142b6e88c",
            "instruction": "call sub_1500BAE10",
            "label": "loc_142B6E88C",
            "refs": [
              {
                "addr": "0x1500bae10",
                "name": "sub_1500BAE10"
              }
            ]
          },
          {
            "addr": "142b6e891",
            "instruction": "mov rdi, qword ptr [rbp+510h+var_200+8]",
            "label": "loc_142B6E891"
          },
          {
            "addr": "142b6e898",
            "instruction": "test rdi, rdi"
          },
          {
            "addr": "142b6e89b",
            "instruction": "jz loc_142B6E92C",
            "refs": [
              {
                "addr": "0x142b6e92c",
                "name": "loc_142B6E92C"
              }
            ]
          },
          {
            "addr": "142b6e8a1",
            "instruction": "mov r14, qword ptr [rbp+510h+var_1F0]"
          },
          {
            "addr": "142b6e8a8",
            "instruction": "cmp rdi, r14"
          },
          {
            "addr": "142b6e8ab",
            "instruction": "jz short loc_142B6E8E2",
            "refs": [
              {
                "addr": "0x142b6e8e2",
                "name": "loc_142B6E8E2"
              }
            ]
          },
          {
            "addr": "142b6e8ad",
            "instruction": "lea r12, [rbp+510h+var_200+8]"
          },
          {
            "addr": "142b6e8b4",
            "instruction": "nop word ptr [rax+rax+00000000h]"
          },
          {
            "addr": "142b6e8c0",
            "instruction": "mov rcx, r12",
            "label": "loc_142B6E8C0"
          },
          {
            "addr": "142b6e8c3",
            "instruction": "mov rdx, rdi"
          },
          {
            "addr": "142b6e8c6",
            "instruction": "call sub_1408D8380",
            "refs": [
              {
                "addr": "0x1408d8380",
                "name": "sub_1408D8380"
              }
            ]
          },
          {
            "addr": "142b6e8cb",
            "instruction": "add rdi, 40h ; '@'"
          },
          {
            "addr": "142b6e8cf",
            "instruction": "cmp rdi, r14"
          },
          {
            "addr": "142b6e8d2",
            "instruction": "jnz short loc_142B6E8C0",
            "refs": [
              {
                "addr": "0x142b6e8c0",
                "name": "loc_142B6E8C0"
              }
            ]
          },
          {
            "addr": "142b6e8d4",
            "instruction": "mov rdi, qword ptr [rbp+510h+var_200+8]"
          },
          {
            "addr": "142b6e8db",
            "instruction": "lea r13, [rbp+510h+var_128]"
          },
          {
            "addr": "142b6e8e2",
            "instruction": "mov rdx, qword ptr [rbp+510h+var_1F0+8]",
            "label": "loc_142B6E8E2"
          },
          {
            "addr": "142b6e8e9",
            "instruction": "sub rdx, rdi"
          },
          {
            "addr": "142b6e8ec",
            "instruction": "cmp rdx, 1000h"
          },
          {
            "addr": "142b6e8f3",
            "instruction": "lea r14, [rbp+510h+var_200+8]"
          },
          {
            "addr": "142b6e8fa",
            "instruction": "jb short loc_142B6E918",
            "refs": [
              {
                "addr": "0x142b6e918",
                "name": "loc_142B6E918"
              }
            ]
          },
          {
            "addr": "142b6e8fc",
            "instruction": "mov rax, [rdi-8]"
          },
          {
            "addr": "142b6e900",
            "instruction": "add rdi, 0FFFFFFFFFFFFFFF8h"
          },
          {
            "addr": "142b6e904",
            "instruction": "sub rdi, rax"
          },
          {
            "addr": "142b6e907",
            "instruction": "cmp rdi, 20h ; ' '"
          },
          {
            "addr": "142b6e90b",
            "instruction": "jnb loc_142B6F239",
            "refs": [
              {
                "addr": "0x142b6f239",
                "name": "loc_142B6F239"
              }
            ]
          },
          {
            "addr": "142b6e911",
            "instruction": "or rdx, 27h"
          },
          {
            "addr": "142b6e915",
            "instruction": "mov rdi, rax"
          },
          {
            "addr": "142b6e918",
            "instruction": "mov rcx, rdi",
            "label": "loc_142B6E918"
          },
          {
            "addr": "142b6e91b",
            "instruction": "call sub_1500BAE10",
            "refs": [
              {
                "addr": "0x1500bae10",
                "name": "sub_1500BAE10"
              }
            ]
          },
          {
            "addr": "142b6e920",
            "instruction": "movups xmmword ptr [r14], xmm6"
          },
          {
            "addr": "142b6e924",
            "instruction": "mov qword ptr [r14+10h], 0"
          },
          {
            "addr": "142b6e92c",
            "instruction": "lea rcx, [rbp+510h+var_210]",
            "label": "loc_142B6E92C"
          },
          {
            "addr": "142b6e933",
            "instruction": "call sub_1408D8440",
            "refs": [
              {
                "addr": "0x1408d8440",
                "name": "sub_1408D8440"
              }
            ]
          },
          {
            "addr": "142b6e938",
            "instruction": "test bl, bl"
          },
          {
            "addr": "142b6e93a",
            "instruction": "mov rbx, [rbp+510h+var_90]"
          },
          {
            "addr": "142b6e941",
            "instruction": "jz loc_142B6E3C9",
            "refs": [
              {
                "addr": "0x142b6e3c9",
                "name": "loc_142B6E3C9"
              }
            ]
          },
          {
            "addr": "142b6e947",
            "instruction": "call _Query_perf_frequency",
            "label": "loc_142B6E947",
            "refs": [
              {
                "addr": "0x1500ca9b0",
                "name": "_Query_perf_frequency"
              }
            ]
          },
          {
            "addr": "142b6e94c",
            "instruction": "mov rdi, rax"
          },
          {
            "addr": "142b6e94f",
            "instruction": "call _Query_perf_counter",
            "refs": [
              {
                "addr": "0x1500ca9c0",
                "name": "_Query_perf_counter"
              }
            ]
          },
          {
            "addr": "142b6e954",
            "instruction": "cmp rdi, 16E3600h"
          },
          {
            "addr": "142b6e95b",
            "instruction": "jz short loc_142B6E976",
            "refs": [
              {
                "addr": "0x142b6e976",
                "name": "loc_142B6E976"
              }
            ]
          },
          {
            "addr": "142b6e95d",
            "instruction": "cmp rdi, 989680h"
          },
          {
            "addr": "142b6e964",
            "instruction": "mov r8, [rbp+510h+var_298]"
          },
          {
            "addr": "142b6e96b",
            "instruction": "jnz short loc_142B6E9D5",
            "refs": [
              {
                "addr": "0x142b6e9d5",
                "name": "loc_142B6E9D5"
              }
            ]
          },
          {
            "addr": "142b6e96d",
            "instruction": "imul rdx, rax, 64h ; 'd'"
          },
          {
            "addr": "142b6e971",
            "instruction": "jmp loc_142B6EA19",
            "refs": [
              {
                "addr": "0x142b6ea19",
                "name": "loc_142B6EA19"
              }
            ]
          },
          {
            "addr": "142b6e976",
            "instruction": "mov rcx, rax",
            "label": "loc_142B6E976"
          },
          {
            "addr": "142b6e979",
            "instruction": "mov r9, 0B2F4FC0794908CF3h"
          },
          {
            "addr": "142b6e983",
            "instruction": "imul r9"
          },
          {
            "addr": "142b6e986",
            "instruction": "mov r8, rdx"
          },
          {
            "addr": "142b6e989",
            "instruction": "add r8, rcx"
          },
          {
            "addr": "142b6e98c",
            "instruction": "mov rax, r8"
          },
          {
            "addr": "142b6e98f",
            "instruction": "shr rax, 3Fh"
          },
          {
            "addr": "142b6e993",
            "instruction": "sar r8, 18h"
          },
          {
            "addr": "142b6e997",
            "instruction": "add r8, rax"
          },
          {
            "addr": "142b6e99a",
            "instruction": "imul rax, r8, 16E3600h"
          },
          {
            "addr": "142b6e9a1",
            "instruction": "sub rcx, rax"
          },
          {
            "addr": "142b6e9a4",
            "instruction": "imul rcx, 3B9ACA00h"
          },
          {
            "addr": "142b6e9ab",
            "instruction": "mov rax, rcx"
          },
          {
            "addr": "142b6e9ae",
            "instruction": "imul r9"
          },
          {
            "addr": "142b6e9b1",
            "instruction": "imul rax, r8, 3B9ACA00h"
          },
          {
            "addr": "142b6e9b8",
            "instruction": "add rdx, rcx"
          },
          {
            "addr": "142b6e9bb",
            "instruction": "mov rcx, rdx"
          },
          {
            "addr": "142b6e9be",
            "instruction": "shr rcx, 3Fh"
          },
          {
            "addr": "142b6e9c2",
            "instruction": "sar rdx, 18h"
          },
          {
            "addr": "142b6e9c6",
            "instruction": "add rdx, rcx"
          },
          {
            "addr": "142b6e9c9",
            "instruction": "add rdx, rax"
          },
          {
            "addr": "142b6e9cc",
            "instruction": "mov r8, [rbp+510h+var_298]"
          },
          {
            "addr": "142b6e9d3",
            "instruction": "jmp short loc_142B6EA19",
            "refs": [
              {
                "addr": "0x142b6ea19",
                "name": "loc_142B6EA19"
              }
            ]
          },
          {
            "addr": "142b6e9d5",
            "instruction": "mov rcx, rax",
            "label": "loc_142B6E9D5"
          },
          {
            "addr": "142b6e9d8",
            "instruction": "or rcx, rdi"
          },
          {
            "addr": "142b6e9db",
            "instruction": "shr rcx, 20h"
          },
          {
            "addr": "142b6e9df",
            "instruction": "jz short loc_142B6E9EB",
            "refs": [
              {
                "addr": "0x142b6e9eb",
                "name": "loc_142B6E9EB"
              }
            ]
          },
          {
            "addr": "142b6e9e1",
            "instruction": "cqo"
          },
          {
            "addr": "142b6e9e3",
            "instruction": "idiv rdi"
          },
          {
            "addr": "142b6e9e6",
            "instruction": "mov rcx, rax"
          },
          {
            "addr": "142b6e9e9",
            "instruction": "jmp short loc_142B6E9F1",
            "refs": [
              {
                "addr": "0x142b6e9f1",
                "name": "loc_142B6E9F1"
              }
            ]
          },
          {
            "addr": "142b6e9eb",
            "instruction": "xor edx, edx",
            "label": "loc_142B6E9EB"
          },
          {
            "addr": "142b6e9ed",
            "instruction": "div edi"
          },
          {
            "addr": "142b6e9ef",
            "instruction": "mov ecx, eax"
          },
          {
            "addr": "142b6e9f1",
            "instruction": "imul rax, rdx, 3B9ACA00h",
            "label": "loc_142B6E9F1"
          },
          {
            "addr": "142b6e9f8",
            "instruction": "mov rdx, rax"
          },
          {
            "addr": "142b6e9fb",
            "instruction": "or rdx, rdi"
          },
          {
            "addr": "142b6e9fe",
            "instruction": "shr rdx, 20h"
          },
          {
            "addr": "142b6ea02",
            "instruction": "jz short loc_142B6EA0B",
            "refs": [
              {
                "addr": "0x142b6ea0b",
                "name": "loc_142B6EA0B"
              }
            ]
          },
          {
            "addr": "142b6ea04",
            "instruction": "cqo"
          },
          {
            "addr": "142b6ea06",
            "instruction": "idiv rdi"
          },
          {
            "addr": "142b6ea09",
            "instruction": "jmp short loc_142B6EA0F",
            "refs": [
              {
                "addr": "0x142b6ea0f",
                "name": "loc_142B6EA0F"
              }
            ]
          },
          {
            "addr": "142b6ea0b",
            "instruction": "xor edx, edx",
            "label": "loc_142B6EA0B"
          },
          {
            "addr": "142b6ea0d",
            "instruction": "div edi"
          },
          {
            "addr": "142b6ea0f",
            "instruction": "imul rdx, rcx, 3B9ACA00h",
            "label": "loc_142B6EA0F"
          },
          {
            "addr": "142b6ea16",
            "instruction": "add rdx, rax"
          },
          {
            "addr": "142b6ea19",
            "instruction": "movzx r9d, [rbp+510h+var_61]",
            "label": "loc_142B6EA19"
          },
          {
            "addr": "142b6ea21",
            "instruction": "xor eax, eax"
          },
          {
            "addr": "142b6ea23",
            "instruction": "cmp rdx, r8"
          },
          {
            "addr": "142b6ea26",
            "instruction": "setle cl"
          },
          {
            "addr": "142b6ea29",
            "instruction": "setnle al"
          },
          {
            "addr": "142b6ea2c",
            "instruction": "lea esi, [rax+rax*2]"
          },
          {
            "addr": "142b6ea2f",
            "instruction": "and r9b, cl"
          },
          {
            "addr": "142b6ea32",
            "instruction": "mov [rbp+510h+var_61], r9b"
          },
          {
            "addr": "142b6ea39",
            "instruction": "test [rbp+510h+var_2B0], 1"
          },
          {
            "addr": "142b6ea40",
            "instruction": "jnz loc_142B6EAEE",
            "refs": [
              {
                "addr": "0x142b6eaee",
                "name": "loc_142B6EAEE"
              }
            ]
          },
          {
            "addr": "142b6ea46",
            "instruction": "mov rdi, [rbp+510h+var_2C8]",
            "label": "loc_142B6EA46"
          },
          {
            "addr": "142b6ea4d",
            "instruction": "test rdi, rdi"
          },
          {
            "addr": "142b6ea50",
            "instruction": "jz loc_142B6EAE2",
            "refs": [
              {
                "addr": "0x142b6eae2",
                "name": "loc_142B6EAE2"
              }
            ]
          },
          {
            "addr": "142b6ea56",
            "instruction": "mov rbx, qword ptr [rbp+510h+var_2C0]"
          },
          {
            "addr": "142b6ea5d",
            "instruction": "cmp rdi, rbx"
          },
          {
            "addr": "142b6ea60",
            "instruction": "jz short loc_142B6EA92",
            "refs": [
              {
                "addr": "0x142b6ea92",
                "name": "loc_142B6EA92"
              }
            ]
          },
          {
            "addr": "142b6ea62",
            "instruction": "lea r12, [rbp+510h+var_2C8]"
          },
          {
            "addr": "142b6ea69",
            "instruction": "nop dword ptr [rax+00000000h]"
          },
          {
            "addr": "142b6ea70",
            "instruction": "mov rcx, r12",
            "label": "loc_142B6EA70"
          },
          {
            "addr": "142b6ea73",
            "instruction": "mov rdx, rdi"
          },
          {
            "addr": "142b6ea76",
            "instruction": "call sub_1408D8380",
            "refs": [
              {
                "addr": "0x1408d8380",
                "name": "sub_1408D8380"
              }
            ]
          },
          {
            "addr": "142b6ea7b",
            "instruction": "add rdi, 40h ; '@'"
          },
          {
            "addr": "142b6ea7f",
            "instruction": "cmp rdi, rbx"
          },
          {
            "addr": "142b6ea82",
            "instruction": "jnz short loc_142B6EA70",
            "refs": [
              {
                "addr": "0x142b6ea70",
                "name": "loc_142B6EA70"
              }
            ]
          },
          {
            "addr": "142b6ea84",
            "instruction": "mov rdi, [rbp+510h+var_2C8]"
          },
          {
            "addr": "142b6ea8b",
            "instruction": "lea r13, [rbp+510h+var_128]"
          },
          {
            "addr": "142b6ea92",
            "instruction": "mov rdx, qword ptr [rbp+510h+var_2C0+8]",
            "label": "loc_142B6EA92"
          },
          {
            "addr": "142b6ea99",
            "instruction": "sub rdx, rdi"
          },
          {
            "addr": "142b6ea9c",
            "instruction": "cmp rdx, 1000h"
          },
          {
            "addr": "142b6eaa3",
            "instruction": "mov rbx, [rbp+510h+var_90]"
          },
          {
            "addr": "142b6eaaa",
            "instruction": "jb short loc_142B6EAC8",
            "refs": [
              {
                "addr": "0x142b6eac8",
                "name": "loc_142B6EAC8"
              }
            ]
          },
          {
            "addr": "142b6eaac",
            "instruction": "mov rax, [rdi-8]"
          },
          {
            "addr": "142b6eab0",
            "instruction": "add rdi, 0FFFFFFFFFFFFFFF8h"
          },
          {
            "addr": "142b6eab4",
            "instruction": "sub rdi, rax"
          },
          {
            "addr": "142b6eab7",
            "instruction": "cmp rdi, 20h ; ' '"
          },
          {
            "addr": "142b6eabb",
            "instruction": "jnb loc_142B6F239",
            "refs": [
              {
                "addr": "0x142b6f239",
                "name": "loc_142B6F239"
              }
            ]
          },
          {
            "addr": "142b6eac1",
            "instruction": "or rdx, 27h"
          },
          {
            "addr": "142b6eac5",
            "instruction": "mov rdi, rax"
          },
          {
            "addr": "142b6eac8",
            "instruction": "mov rcx, rdi",
            "label": "loc_142B6EAC8"
          },
          {
            "addr": "142b6eacb",
            "instruction": "call sub_1500BAE10",
            "refs": [
              {
                "addr": "0x1500bae10",
                "name": "sub_1500BAE10"
              }
            ]
          },
          {
            "addr": "142b6ead0",
            "instruction": "lea rax, [rbp+510h+var_2C8]"
          },
          {
            "addr": "142b6ead7",
            "instruction": "movups xmmword ptr [rax], xmm6"
          },
          {
            "addr": "142b6eada",
            "instruction": "mov qword ptr [rax+10h], 0"
          },
          {
            "addr": "142b6eae2",
            "instruction": "lea rcx, [rbp+510h+var_2E0]",
            "label": "loc_142B6EAE2"
          },
          {
            "addr": "142b6eae9",
            "instruction": "call sub_1408D8440",
            "refs": [
              {
                "addr": "0x1408d8440",
                "name": "sub_1408D8440"
              }
            ]
          },
          {
            "addr": "142b6eaee",
            "instruction": "test esi, esi",
            "label": "loc_142B6EAEE"
          },
          {
            "addr": "142b6eaf0",
            "instruction": "setz sil"
          },
          {
            "addr": "142b6eaf4",
            "instruction": "mov rdi, [rbp+510h+var_F8]",
            "label": "loc_142B6EAF4"
          },
          {
            "addr": "142b6eafb",
            "instruction": "test rdi, rdi"
          },
          {
            "addr": "142b6eafe",
            "instruction": "jz short loc_142B6EB2B",
            "refs": [
              {
                "addr": "0x142b6eb2b",
                "name": "loc_142B6EB2B"
              }
            ]
          },
          {
            "addr": "142b6eb00",
            "instruction": "lock dec dword ptr [rdi+8]"
          },
          {
            "addr": "142b6eb04",
            "instruction": "jnz short loc_142B6EB2B",
            "refs": [
              {
                "addr": "0x142b6eb2b",
                "name": "loc_142B6EB2B"
              }
            ]
          },
          {
            "addr": "142b6eb06",
            "instruction": "mov rax, [rdi]"
          },
          {
            "addr": "142b6eb09",
            "instruction": "mov rax, [rax]"
          },
          {
            "addr": "142b6eb0c",
            "instruction": "mov rcx, rdi"
          },
          {
            "addr": "142b6eb0f",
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
            "addr": "142b6eb15",
            "instruction": "lock dec dword ptr [rdi+0Ch]"
          },
          {
            "addr": "142b6eb19",
            "instruction": "jnz short loc_142B6EB2B",
            "refs": [
              {
                "addr": "0x142b6eb2b",
                "name": "loc_142B6EB2B"
              }
            ]
          },
          {
            "addr": "142b6eb1b",
            "instruction": "mov rax, [rdi]"
          },
          {
            "addr": "142b6eb1e",
            "instruction": "mov rax, [rax+8]"
          },
          {
            "addr": "142b6eb22",
            "instruction": "mov rcx, rdi"
          },
          {
            "addr": "142b6eb25",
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
            "addr": "142b6eb2b",
            "instruction": "mov rdi, [rbp+510h+Src]",
            "label": "loc_142B6EB2B"
          },
          {
            "addr": "142b6eb32",
            "instruction": "lea rax, off_150286938",
            "label": "loc_142B6EB32",
            "refs": [
              {
                "addr": "0x150286938",
                "name": "off_150286938"
              }
            ]
          },
          {
            "addr": "142b6eb39",
            "instruction": "mov [rbp+510h+var_380], rax"
          },
          {
            "addr": "142b6eb40",
            "instruction": "mov rax, [rbp+510h+var_360]"
          },
          {
            "addr": "142b6eb47",
            "instruction": "cmp rax, 10h"
          },
          {
            "addr": "142b6eb4b",
            "instruction": "jb short loc_142B6EB85",
            "refs": [
              {
                "addr": "0x142b6eb85",
                "name": "loc_142B6EB85"
              }
            ]
          },
          {
            "addr": "142b6eb4d",
            "instruction": "mov rcx, qword ptr [rbp+510h+var_378]"
          },
          {
            "addr": "142b6eb54",
            "instruction": "lea rdx, [rax+1]"
          },
          {
            "addr": "142b6eb58",
            "instruction": "cmp rdx, 1000h"
          },
          {
            "addr": "142b6eb5f",
            "instruction": "jb short loc_142B6EB80",
            "refs": [
              {
                "addr": "0x142b6eb80",
                "name": "loc_142B6EB80"
              }
            ]
          },
          {
            "addr": "142b6eb61",
            "instruction": "mov r8, [rcx-8]"
          },
          {
            "addr": "142b6eb65",
            "instruction": "add rcx, 0FFFFFFFFFFFFFFF8h"
          },
          {
            "addr": "142b6eb69",
            "instruction": "sub rcx, r8"
          },
          {
            "addr": "142b6eb6c",
            "instruction": "cmp rcx, 20h ; ' '"
          },
          {
            "addr": "142b6eb70",
            "instruction": "jnb loc_142B6F239",
            "refs": [
              {
                "addr": "0x142b6f239",
                "name": "loc_142B6F239"
              }
            ]
          },
          {
            "addr": "142b6eb76",
            "instruction": "add rax, 28h ; '('"
          },
          {
            "addr": "142b6eb7a",
            "instruction": "mov rdx, rax"
          },
          {
            "addr": "142b6eb7d",
            "instruction": "mov rcx, r8"
          },
          {
            "addr": "142b6eb80",
            "instruction": "call sub_1500BAE10",
            "label": "loc_142B6EB80",
            "refs": [
              {
                "addr": "0x1500bae10",
                "name": "sub_1500BAE10"
              }
            ]
          },
          {
            "addr": "142b6eb85",
            "instruction": "test sil, sil",
            "label": "loc_142B6EB85"
          },
          {
            "addr": "142b6eb88",
            "instruction": "jnz loc_142B6CE8F",
            "refs": [
              {
                "addr": "0x142b6ce8f",
                "name": "loc_142B6CE8F"
              }
            ]
          },
          {
            "addr": "142b6eb8e",
            "instruction": "jmp loc_142B6ED50",
            "refs": [
              {
                "addr": "0x142b6ed50",
                "name": "loc_142B6ED50"
              }
            ]
          },
          {
            "addr": "142b6eb93",
            "instruction": "mov rcx, r12",
            "label": "loc_142B6EB93"
          },
          {
            "addr": "142b6eb96",
            "instruction": "call sub_141320A60",
            "refs": [
              {
                "addr": "0x141320a60",
                "name": "sub_141320A60"
              }
            ]
          },
          {
            "addr": "142b6eb9b",
            "instruction": "nop"
          },
          {
            "addr": "142b6eb9c",
            "instruction": "jmp loc_142B6D3FD",
            "refs": [
              {
                "addr": "0x142b6d3fd",
                "name": "loc_142B6D3FD"
              }
            ]
          },
          {
            "addr": "142b6eba1",
            "instruction": "lea rcx, [rbp+510h+var_150]",
            "label": "loc_142B6EBA1"
          },
          {
            "addr": "142b6eba8",
            "instruction": "call sub_142B8D210",
            "refs": [
              {
                "addr": "0x142b8d210",
                "name": "sub_142B8D210"
              }
            ]
          },
          {
            "addr": "142b6ebad",
            "instruction": "nop"
          },
          {
            "addr": "142b6ebae",
            "instruction": "movdqa xmm0, [rbp+510h+var_150]"
          },
          {
            "addr": "142b6ebb6",
            "instruction": "movdqa xmm1, [rbp+510h+var_140]"
          },
          {
            "addr": "142b6ebbe",
            "instruction": "movaps xmm2, xmmword ptr [rbp+3E0h]"
          },
          {
            "addr": "142b6ebc5",
            "instruction": "movaps xmm3, [rbp+510h+var_120]"
          },
          {
            "addr": "142b6ebcc",
            "instruction": "movdqa xmmword ptr [rbp+510h+SRWLock], xmm0"
          },
          {
            "addr": "142b6ebd4",
            "instruction": "movdqa [rbp+510h+var_210], xmm1"
          },
          {
            "addr": "142b6ebdc",
            "instruction": "movaps [rbp+510h+var_140], xmm6"
          }
        ],
        "stack_frame": [
          {
            "name": "var_5E8",
            "offset": "0x150",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_580",
            "offset": "0x1b8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "Reserved",
            "offset": "0x1c8",
            "size": "0x8",
            "type": "uintptr_t"
          },
          {
            "name": "var_568",
            "offset": "0x1d0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_560",
            "offset": "0x1d8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_558",
            "offset": "0x1e0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_550",
            "offset": "0x1e8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_548",
            "offset": "0x1f0",
            "size": "0x4",
            "type": "_DWORD"
          },
          {
            "name": "var_540",
            "offset": "0x1f8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_538",
            "offset": "0x200",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_530",
            "offset": "0x208",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_528",
            "offset": "0x210",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_516",
            "offset": "0x222",
            "size": "0x2",
            "type": "_WORD"
          },
          {
            "name": "var_514",
            "offset": "0x224",
            "size": "0x4",
            "type": "_DWORD"
          },
          {
            "name": "var_510",
            "offset": "0x228",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_498",
            "offset": "0x2a0",
            "size": "0x4",
            "type": "_DWORD"
          },
          {
            "name": "var_490",
            "offset": "0x2a8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_488",
            "offset": "0x2b0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_480",
            "offset": "0x2b8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_470",
            "offset": "0x2c8",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_468",
            "offset": "0x2d0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_460",
            "offset": "0x2d8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_458",
            "offset": "0x2e0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_450",
            "offset": "0x2e8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_448",
            "offset": "0x2f0",
            "size": "0x4",
            "type": "_DWORD"
          },
          {
            "name": "var_440",
            "offset": "0x2f8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_438",
            "offset": "0x300",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_430",
            "offset": "0x308",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_428",
            "offset": "0x310",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_420",
            "offset": "0x318",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_418",
            "offset": "0x320",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_410",
            "offset": "0x328",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_400",
            "offset": "0x338",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_3F0",
            "offset": "0x348",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_3E0",
            "offset": "0x358",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_3D0",
            "offset": "0x368",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_3C8",
            "offset": "0x370",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_3C0",
            "offset": "0x378",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_3B8",
            "offset": "0x380",
            "size": "0x18",
            "type": "char[24]"
          },
          {
            "name": "var_3A0",
            "offset": "0x398",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_398",
            "offset": "0x3a0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_390",
            "offset": "0x3a8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_388",
            "offset": "0x3b0",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_380",
            "offset": "0x3b8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_378",
            "offset": "0x3c0",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_368",
            "offset": "0x3d0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_360",
            "offset": "0x3d8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_358",
            "offset": "0x3e0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_350",
            "offset": "0x3e8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_348",
            "offset": "0x3f0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_340",
            "offset": "0x3f8",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_338",
            "offset": "0x400",
            "size": "0x8",
            "type": "char[8]"
          },
          {
            "name": "var_330",
            "offset": "0x408",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_320",
            "offset": "0x418",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_318",
            "offset": "0x420",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_310",
            "offset": "0x428",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_308",
            "offset": "0x430",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_300",
            "offset": "0x438",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2F8",
            "offset": "0x440",
            "size": "0x8",
            "type": "_Mtx_t"
          },
          {
            "name": "var_2F0",
            "offset": "0x448",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_2E0",
            "offset": "0x458",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_2C8",
            "offset": "0x470",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2C0",
            "offset": "0x478",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_2B0",
            "offset": "0x488",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_2A8",
            "offset": "0x490",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2A0",
            "offset": "0x498",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_298",
            "offset": "0x4a0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_290",
            "offset": "0x4a8",
            "size": "0x10",
            "type": "void *[2]"
          },
          {
            "name": "var_280",
            "offset": "0x4b8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_270",
            "offset": "0x4c8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_260",
            "offset": "0x4d8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_250",
            "offset": "0x4e8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_240",
            "offset": "0x4f8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_230",
            "offset": "0x508",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "SRWLock",
            "offset": "0x518",
            "size": "0x10",
            "type": "PSRWLOCK[2]"
          },
          {
            "name": "var_210",
            "offset": "0x528",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_200",
            "offset": "0x538",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_1F0",
            "offset": "0x548",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_1E0",
            "offset": "0x558",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_1D0",
            "offset": "0x568",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_170",
            "offset": "0x5c8",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_168",
            "offset": "0x5d0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_160",
            "offset": "0x5d8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_150",
            "offset": "0x5e8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_140",
            "offset": "0x5f8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_128",
            "offset": "0x610",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_120",
            "offset": "0x618",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_110",
            "offset": "0x628",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_108",
            "offset": "0x630",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_100",
            "offset": "0x638",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_F8",
            "offset": "0x640",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_F0",
            "offset": "0x648",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_E0",
            "offset": "0x658",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_D0",
            "offset": "0x668",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_C0",
            "offset": "0x678",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_B0",
            "offset": "0x688",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_9C",
            "offset": "0x69c",
            "size": "0x4",
            "type": "_DWORD"
          },
          {
            "name": "var_98",
            "offset": "0x6a0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_90",
            "offset": "0x6a8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_84",
            "offset": "0x6b4",
            "size": "0x4",
            "type": "_DWORD"
          },
          {
            "name": "var_80",
            "offset": "0x6b8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_72",
            "offset": "0x6c6",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_71",
            "offset": "0x6c7",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "Src",
            "offset": "0x6c8",
            "size": "0x8",
            "type": "void *"
          },
          {
            "name": "var_61",
            "offset": "0x6d7",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_60",
            "offset": "0x6d8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_50",
            "offset": "0x6e8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "__saved_registers",
            "offset": "0x738",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "__return_address",
            "offset": "0x740",
            "size": "0x8",
            "type": "_UNKNOWN *"
          },
          {
            "name": "arg_8",
            "offset": "0x750",
            "size": "0x8",
            "type": "_QWORD"
          }
        ],
        "return_type": "int",
        "arguments": [
          {
            "name": "arg0",
            "type": "__int64 *"
          },
          {
            "name": "arg1",
            "type": "__m128i *"
          }
        ]
      },
      "instruction_count": 300,
      "total_instructions": null,
      "cursor": {
        "next": 1800
      }
    },
    {
      "addr": "0x142B6C910",
      "asm": {
        "name": "sub_142B6C910",
        "start_ea": "0x142b6c910",
        "segment": ".text",
        "lines": [
          {
            "addr": "142b6ebe3",
            "instruction": "movaps xmmword ptr [rbp+3E0h], xmm6"
          },
          {
            "addr": "142b6ebea",
            "instruction": "movaps [rbp+510h+var_200], xmm2"
          },
          {
            "addr": "142b6ebf1",
            "instruction": "movaps [rbp+510h+var_120], xmm6"
          },
          {
            "addr": "142b6ebf8",
            "instruction": "movaps [rbp+510h+var_1F0], xmm3"
          },
          {
            "addr": "142b6ebff",
            "instruction": "lea rcx, [rbp+510h+var_3C8]"
          },
          {
            "addr": "142b6ec06",
            "instruction": "lea rdx, [rbp+510h+SRWLock]"
          },
          {
            "addr": "142b6ec0d",
            "instruction": "call sub_1408AF940",
            "refs": [
              {
                "addr": "0x1408af940",
                "name": "sub_1408AF940"
              }
            ]
          },
          {
            "addr": "142b6ec12",
            "instruction": "nop"
          },
          {
            "addr": "142b6ec13",
            "instruction": "jmp loc_142B6DF59",
            "refs": [
              {
                "addr": "0x142b6df59",
                "name": "loc_142B6DF59"
              }
            ]
          },
          {
            "addr": "142b6ec18",
            "instruction": "lea rcx, [rbp+510h+var_270]",
            "label": "loc_142B6EC18"
          },
          {
            "addr": "142b6ec1f",
            "instruction": "mov edx, dword ptr [rbp+510h+var_80]"
          },
          {
            "addr": "142b6ec25",
            "instruction": "call sub_142B8D310",
            "refs": [
              {
                "addr": "0x142b8d310",
                "name": "sub_142B8D310"
              }
            ]
          },
          {
            "addr": "142b6ec2a",
            "instruction": "nop"
          },
          {
            "addr": "142b6ec2b",
            "instruction": "movdqa xmm0, [rbp+510h+var_270]"
          },
          {
            "addr": "142b6ec33",
            "instruction": "movdqa xmm1, [rbp+510h+var_260]"
          },
          {
            "addr": "142b6ec3b",
            "instruction": "movaps xmm2, [rbp+510h+var_250]"
          },
          {
            "addr": "142b6ec42",
            "instruction": "movaps xmm3, [rbp+510h+var_240]"
          },
          {
            "addr": "142b6ec49",
            "instruction": "movdqa xmmword ptr [rbp+510h+SRWLock], xmm0"
          },
          {
            "addr": "142b6ec51",
            "instruction": "movdqa [rbp+510h+var_210], xmm1"
          },
          {
            "addr": "142b6ec59",
            "instruction": "movaps [rbp+510h+var_260], xmm6"
          },
          {
            "addr": "142b6ec60",
            "instruction": "movaps [rbp+510h+var_250], xmm6"
          },
          {
            "addr": "142b6ec67",
            "instruction": "movaps [rbp+510h+var_200], xmm2"
          },
          {
            "addr": "142b6ec6e",
            "instruction": "movaps [rbp+510h+var_240], xmm6"
          },
          {
            "addr": "142b6ec75",
            "instruction": "movaps [rbp+510h+var_1F0], xmm3"
          },
          {
            "addr": "142b6ec7c",
            "instruction": "lea rcx, [rbp+510h+var_3C8]"
          },
          {
            "addr": "142b6ec83",
            "instruction": "lea rdx, [rbp+510h+SRWLock]"
          },
          {
            "addr": "142b6ec8a",
            "instruction": "call sub_1408AF940",
            "refs": [
              {
                "addr": "0x1408af940",
                "name": "sub_1408AF940"
              }
            ]
          },
          {
            "addr": "142b6ec8f",
            "instruction": "nop"
          },
          {
            "addr": "142b6ec90",
            "instruction": "test [rbp+510h+var_230], 1",
            "label": "loc_142B6EC90"
          },
          {
            "addr": "142b6ec97",
            "instruction": "jnz loc_142B6DF59",
            "refs": [
              {
                "addr": "0x142b6df59",
                "name": "loc_142B6DF59"
              }
            ]
          },
          {
            "addr": "142b6ec9d",
            "instruction": "mov r14, qword ptr [rbp+510h+var_250+8]"
          },
          {
            "addr": "142b6eca4",
            "instruction": "test r14, r14"
          },
          {
            "addr": "142b6eca7",
            "instruction": "jz short loc_142B6ED24",
            "refs": [
              {
                "addr": "0x142b6ed24",
                "name": "loc_142B6ED24"
              }
            ]
          },
          {
            "addr": "142b6eca9",
            "instruction": "mov rsi, qword ptr [rbp+510h+var_240]"
          },
          {
            "addr": "142b6ecb0",
            "instruction": "cmp r14, rsi"
          },
          {
            "addr": "142b6ecb3",
            "instruction": "jz short loc_142B6ECD4",
            "refs": [
              {
                "addr": "0x142b6ecd4",
                "name": "loc_142B6ECD4"
              }
            ]
          },
          {
            "addr": "142b6ecb5",
            "instruction": "lea rcx, [rbp+510h+var_250+8]",
            "label": "loc_142B6ECB5"
          },
          {
            "addr": "142b6ecbc",
            "instruction": "mov rdx, r14"
          },
          {
            "addr": "142b6ecbf",
            "instruction": "call sub_1408D8380",
            "refs": [
              {
                "addr": "0x1408d8380",
                "name": "sub_1408D8380"
              }
            ]
          },
          {
            "addr": "142b6ecc4",
            "instruction": "add r14, 40h ; '@'"
          },
          {
            "addr": "142b6ecc8",
            "instruction": "cmp r14, rsi"
          },
          {
            "addr": "142b6eccb",
            "instruction": "jnz short loc_142B6ECB5",
            "refs": [
              {
                "addr": "0x142b6ecb5",
                "name": "loc_142B6ECB5"
              }
            ]
          },
          {
            "addr": "142b6eccd",
            "instruction": "mov r14, qword ptr [rbp+510h+var_250+8]"
          },
          {
            "addr": "142b6ecd4",
            "instruction": "mov rdx, qword ptr [rbp+510h+var_240+8]",
            "label": "loc_142B6ECD4"
          },
          {
            "addr": "142b6ecdb",
            "instruction": "sub rdx, r14"
          },
          {
            "addr": "142b6ecde",
            "instruction": "cmp rdx, 1000h"
          },
          {
            "addr": "142b6ece5",
            "instruction": "lea rsi, [rbp+510h+var_250+8]"
          },
          {
            "addr": "142b6ecec",
            "instruction": "jb short loc_142B6ED0A",
            "refs": [
              {
                "addr": "0x142b6ed0a",
                "name": "loc_142B6ED0A"
              }
            ]
          },
          {
            "addr": "142b6ecee",
            "instruction": "mov rax, [r14-8]"
          },
          {
            "addr": "142b6ecf2",
            "instruction": "add r14, 0FFFFFFFFFFFFFFF8h"
          },
          {
            "addr": "142b6ecf6",
            "instruction": "sub r14, rax"
          },
          {
            "addr": "142b6ecf9",
            "instruction": "cmp r14, 20h ; ' '"
          },
          {
            "addr": "142b6ecfd",
            "instruction": "jnb loc_142B6F239",
            "refs": [
              {
                "addr": "0x142b6f239",
                "name": "loc_142B6F239"
              }
            ]
          },
          {
            "addr": "142b6ed03",
            "instruction": "or rdx, 27h"
          },
          {
            "addr": "142b6ed07",
            "instruction": "mov r14, rax"
          },
          {
            "addr": "142b6ed0a",
            "instruction": "mov rcx, r14",
            "label": "loc_142B6ED0A"
          },
          {
            "addr": "142b6ed0d",
            "instruction": "call sub_1500BAE10",
            "refs": [
              {
                "addr": "0x1500bae10",
                "name": "sub_1500BAE10"
              }
            ]
          },
          {
            "addr": "142b6ed12",
            "instruction": "movups xmmword ptr [rsi], xmm6"
          },
          {
            "addr": "142b6ed15",
            "instruction": "mov qword ptr [rsi+10h], 0"
          },
          {
            "addr": "142b6ed1d",
            "instruction": "lea rsi, [rbp+510h+var_2C8]"
          },
          {
            "addr": "142b6ed24",
            "instruction": "lea rcx, [rbp+510h+var_260]",
            "label": "loc_142B6ED24"
          },
          {
            "addr": "142b6ed2b",
            "instruction": "call sub_1408D8440",
            "refs": [
              {
                "addr": "0x1408d8440",
                "name": "sub_1408D8440"
              }
            ]
          },
          {
            "addr": "142b6ed30",
            "instruction": "jmp loc_142B6DF59",
            "refs": [
              {
                "addr": "0x142b6df59",
                "name": "loc_142B6DF59"
              }
            ]
          },
          {
            "addr": "142b6ed35",
            "instruction": "cmp ecx, 2",
            "label": "loc_142B6ED35"
          },
          {
            "addr": "142b6ed38",
            "instruction": "jnz short loc_142B6ED50",
            "refs": [
              {
                "addr": "0x142b6ed50",
                "name": "loc_142B6ED50"
              }
            ]
          },
          {
            "addr": "142b6ed3a",
            "instruction": "mov rcx, r15"
          },
          {
            "addr": "142b6ed3d",
            "instruction": "mov rdx, [rbp+510h+Src]"
          },
          {
            "addr": "142b6ed44",
            "instruction": "mov r8d, 9Fh"
          },
          {
            "addr": "142b6ed4a",
            "instruction": "call sub_142B6FC90",
            "refs": [
              {
                "addr": "0x142b6fc90",
                "name": "sub_142B6FC90"
              }
            ]
          },
          {
            "addr": "142b6ed4f",
            "instruction": "nop"
          },
          {
            "addr": "142b6ed50",
            "instruction": "mov rdi, [rbp+510h+var_2A0]",
            "label": "loc_142B6ED50"
          },
          {
            "addr": "142b6ed57",
            "instruction": "test rdi, rdi"
          },
          {
            "addr": "142b6ed5a",
            "instruction": "jz loc_142B6EEC0",
            "refs": [
              {
                "addr": "0x142b6eec0",
                "name": "loc_142B6EEC0"
              }
            ]
          },
          {
            "addr": "142b6ed60",
            "instruction": "lock dec dword ptr [rdi+8]"
          },
          {
            "addr": "142b6ed64",
            "instruction": "jnz loc_142B6EEC0",
            "refs": [
              {
                "addr": "0x142b6eec0",
                "name": "loc_142B6EEC0"
              }
            ]
          },
          {
            "addr": "142b6ed6a",
            "instruction": "mov rax, [rdi]"
          },
          {
            "addr": "142b6ed6d",
            "instruction": "mov rax, [rax]"
          },
          {
            "addr": "142b6ed70",
            "instruction": "mov rcx, rdi"
          },
          {
            "addr": "142b6ed73",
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
            "addr": "142b6ed79",
            "instruction": "lock dec dword ptr [rdi+0Ch]"
          },
          {
            "addr": "142b6ed7d",
            "instruction": "jnz loc_142B6EEC0",
            "refs": [
              {
                "addr": "0x142b6eec0",
                "name": "loc_142B6EEC0"
              }
            ]
          },
          {
            "addr": "142b6ed83",
            "instruction": "mov rax, [rdi]"
          },
          {
            "addr": "142b6ed86",
            "instruction": "mov rax, [rax+8]"
          },
          {
            "addr": "142b6ed8a",
            "instruction": "mov rcx, rdi"
          },
          {
            "addr": "142b6ed8d",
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
            "addr": "142b6ed93",
            "instruction": "jmp loc_142B6EEC0",
            "refs": [
              {
                "addr": "0x142b6eec0",
                "name": "loc_142B6EEC0"
              }
            ]
          },
          {
            "addr": "142b6ed98",
            "instruction": "mov rcx, rax",
            "label": "loc_142B6ED98"
          },
          {
            "addr": "142b6ed9b",
            "instruction": "mov r9, 0B2F4FC0794908CF3h"
          },
          {
            "addr": "142b6eda5",
            "instruction": "imul r9"
          },
          {
            "addr": "142b6eda8",
            "instruction": "mov r8, rdx"
          },
          {
            "addr": "142b6edab",
            "instruction": "add r8, rcx"
          },
          {
            "addr": "142b6edae",
            "instruction": "mov rax, r8"
          },
          {
            "addr": "142b6edb1",
            "instruction": "shr rax, 3Fh"
          },
          {
            "addr": "142b6edb5",
            "instruction": "sar r8, 18h"
          },
          {
            "addr": "142b6edb9",
            "instruction": "add r8, rax"
          },
          {
            "addr": "142b6edbc",
            "instruction": "imul rax, r8, 16E3600h"
          },
          {
            "addr": "142b6edc3",
            "instruction": "sub rcx, rax"
          },
          {
            "addr": "142b6edc6",
            "instruction": "imul rcx, 3B9ACA00h"
          },
          {
            "addr": "142b6edcd",
            "instruction": "mov rax, rcx"
          },
          {
            "addr": "142b6edd0",
            "instruction": "imul r9"
          },
          {
            "addr": "142b6edd3",
            "instruction": "imul rax, r8, 3B9ACA00h"
          },
          {
            "addr": "142b6edda",
            "instruction": "add rdx, rcx"
          },
          {
            "addr": "142b6eddd",
            "instruction": "mov rcx, rdx"
          },
          {
            "addr": "142b6ede0",
            "instruction": "shr rcx, 3Fh"
          },
          {
            "addr": "142b6ede4",
            "instruction": "sar rdx, 18h"
          },
          {
            "addr": "142b6ede8",
            "instruction": "add rdx, rcx"
          },
          {
            "addr": "142b6edeb",
            "instruction": "jmp short loc_142B6EE2E",
            "refs": [
              {
                "addr": "0x142b6ee2e",
                "name": "loc_142B6EE2E"
              }
            ]
          },
          {
            "addr": "142b6eded",
            "instruction": "mov rcx, rax",
            "label": "loc_142B6EDED"
          },
          {
            "addr": "142b6edf0",
            "instruction": "or rcx, rdi"
          },
          {
            "addr": "142b6edf3",
            "instruction": "shr rcx, 20h"
          },
          {
            "addr": "142b6edf7",
            "instruction": "jz short loc_142B6EE03",
            "refs": [
              {
                "addr": "0x142b6ee03",
                "name": "loc_142B6EE03"
              }
            ]
          },
          {
            "addr": "142b6edf9",
            "instruction": "cqo"
          },
          {
            "addr": "142b6edfb",
            "instruction": "idiv rdi"
          },
          {
            "addr": "142b6edfe",
            "instruction": "mov rcx, rax"
          },
          {
            "addr": "142b6ee01",
            "instruction": "jmp short loc_142B6EE09",
            "refs": [
              {
                "addr": "0x142b6ee09",
                "name": "loc_142B6EE09"
              }
            ]
          },
          {
            "addr": "142b6ee03",
            "instruction": "xor edx, edx",
            "label": "loc_142B6EE03"
          },
          {
            "addr": "142b6ee05",
            "instruction": "div edi"
          },
          {
            "addr": "142b6ee07",
            "instruction": "mov ecx, eax"
          },
          {
            "addr": "142b6ee09",
            "instruction": "imul rax, rdx, 3B9ACA00h",
            "label": "loc_142B6EE09"
          },
          {
            "addr": "142b6ee10",
            "instruction": "mov rdx, rax"
          },
          {
            "addr": "142b6ee13",
            "instruction": "or rdx, rdi"
          },
          {
            "addr": "142b6ee16",
            "instruction": "shr rdx, 20h"
          },
          {
            "addr": "142b6ee1a",
            "instruction": "jz short loc_142B6EE23",
            "refs": [
              {
                "addr": "0x142b6ee23",
                "name": "loc_142B6EE23"
              }
            ]
          },
          {
            "addr": "142b6ee1c",
            "instruction": "cqo"
          },
          {
            "addr": "142b6ee1e",
            "instruction": "idiv rdi"
          },
          {
            "addr": "142b6ee21",
            "instruction": "jmp short loc_142B6EE27",
            "refs": [
              {
                "addr": "0x142b6ee27",
                "name": "loc_142B6EE27"
              }
            ]
          },
          {
            "addr": "142b6ee23",
            "instruction": "xor edx, edx",
            "label": "loc_142B6EE23"
          },
          {
            "addr": "142b6ee25",
            "instruction": "div edi"
          },
          {
            "addr": "142b6ee27",
            "instruction": "imul rdx, rcx, 3B9ACA00h",
            "label": "loc_142B6EE27"
          },
          {
            "addr": "142b6ee2e",
            "instruction": "add rdx, rax",
            "label": "loc_142B6EE2E"
          },
          {
            "addr": "142b6ee31",
            "instruction": "mov rax, [rbp+510h+Src]",
            "label": "loc_142B6EE31"
          },
          {
            "addr": "142b6ee38",
            "instruction": "cmp rdx, rsi"
          },
          {
            "addr": "142b6ee3b",
            "instruction": "jle short loc_142B6EEB9",
            "refs": [
              {
                "addr": "0x142b6eeb9",
                "name": "loc_142B6EEB9"
              }
            ]
          },
          {
            "addr": "142b6ee3d",
            "instruction": "movaps xmmword ptr [rbp+510h+SRWLock], xmm6"
          },
          {
            "addr": "142b6ee44",
            "instruction": "mov qword ptr [rbp+510h+var_210], 0"
          },
          {
            "addr": "142b6ee4f",
            "instruction": "mov qword ptr [rbp+510h+var_210+8], 0Fh"
          },
          {
            "addr": "142b6ee5a",
            "instruction": "mov r8d, [rax+19Ch]"
          },
          {
            "addr": "142b6ee61",
            "instruction": "mov rcx, r15",
            "label": "loc_142B6EE61"
          },
          {
            "addr": "142b6ee64",
            "instruction": "mov rdx, rax"
          },
          {
            "addr": "142b6ee67",
            "instruction": "lea r9, [rbp+510h+SRWLock]"
          },
          {
            "addr": "142b6ee6e",
            "instruction": "call sub_142B6FA00",
            "refs": [
              {
                "addr": "0x142b6fa00",
                "name": "sub_142B6FA00"
              }
            ]
          },
          {
            "addr": "142b6ee73",
            "instruction": "nop"
          },
          {
            "addr": "142b6ee74",
            "instruction": "mov rax, qword ptr [rbp+510h+var_210+8]",
            "label": "loc_142B6EE74"
          },
          {
            "addr": "142b6ee7b",
            "instruction": "cmp rax, 10h"
          },
          {
            "addr": "142b6ee7f",
            "instruction": "jb short loc_142B6EEB9",
            "refs": [
              {
                "addr": "0x142b6eeb9",
                "name": "loc_142B6EEB9"
              }
            ]
          },
          {
            "addr": "142b6ee81",
            "instruction": "mov rcx, [rbp+510h+SRWLock]"
          },
          {
            "addr": "142b6ee88",
            "instruction": "lea rdx, [rax+1]"
          },
          {
            "addr": "142b6ee8c",
            "instruction": "cmp rdx, 1000h"
          },
          {
            "addr": "142b6ee93",
            "instruction": "jb short loc_142B6EEB4",
            "refs": [
              {
                "addr": "0x142b6eeb4",
                "name": "loc_142B6EEB4"
              }
            ]
          },
          {
            "addr": "142b6ee95",
            "instruction": "mov r8, [rcx-8]"
          },
          {
            "addr": "142b6ee99",
            "instruction": "add rcx, 0FFFFFFFFFFFFFFF8h"
          },
          {
            "addr": "142b6ee9d",
            "instruction": "sub rcx, r8"
          },
          {
            "addr": "142b6eea0",
            "instruction": "cmp rcx, 20h ; ' '"
          },
          {
            "addr": "142b6eea4",
            "instruction": "jnb loc_142B6F239",
            "refs": [
              {
                "addr": "0x142b6f239",
                "name": "loc_142B6F239"
              }
            ]
          },
          {
            "addr": "142b6eeaa",
            "instruction": "add rax, 28h ; '('"
          },
          {
            "addr": "142b6eeae",
            "instruction": "mov rdx, rax"
          },
          {
            "addr": "142b6eeb1",
            "instruction": "mov rcx, r8"
          },
          {
            "addr": "142b6eeb4",
            "instruction": "call sub_1500BAE10",
            "label": "loc_142B6EEB4",
            "refs": [
              {
                "addr": "0x1500bae10",
                "name": "sub_1500BAE10"
              }
            ]
          },
          {
            "addr": "142b6eeb9",
            "instruction": "mov [rbp+510h+var_61], 1",
            "label": "loc_142B6EEB9"
          },
          {
            "addr": "142b6eec0",
            "instruction": "mov rdi, qword ptr [rbp+510h+var_160+8]",
            "label": "loc_142B6EEC0"
          },
          {
            "addr": "142b6eec7",
            "instruction": "test rdi, rdi"
          },
          {
            "addr": "142b6eeca",
            "instruction": "jz short loc_142B6EF00",
            "refs": [
              {
                "addr": "0x142b6ef00",
                "name": "loc_142B6EF00"
              }
            ]
          },
          {
            "addr": "142b6eecc",
            "instruction": "lock dec dword ptr [rdi+8]"
          },
          {
            "addr": "142b6eed0",
            "instruction": "jnz short loc_142B6EF00",
            "refs": [
              {
                "addr": "0x142b6ef00",
                "name": "loc_142B6EF00"
              }
            ]
          },
          {
            "addr": "142b6eed2",
            "instruction": "mov rax, [rdi]"
          },
          {
            "addr": "142b6eed5",
            "instruction": "mov rax, [rax]"
          },
          {
            "addr": "142b6eed8",
            "instruction": "mov rcx, rdi"
          },
          {
            "addr": "142b6eedb",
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
            "addr": "142b6eee1",
            "instruction": "lock dec dword ptr [rdi+0Ch]"
          },
          {
            "addr": "142b6eee5",
            "instruction": "jnz short loc_142B6EF00",
            "refs": [
              {
                "addr": "0x142b6ef00",
                "name": "loc_142B6EF00"
              }
            ]
          },
          {
            "addr": "142b6eee7",
            "instruction": "mov rax, [rdi]"
          },
          {
            "addr": "142b6eeea",
            "instruction": "mov rax, [rax+8]"
          },
          {
            "addr": "142b6eeee",
            "instruction": "mov rcx, rdi"
          },
          {
            "addr": "142b6eef1",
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
            "addr": "142b6eef7",
            "instruction": "nop word ptr [rax+rax+00000000h]"
          },
          {
            "addr": "142b6ef00",
            "instruction": "mov rcx, cs:off_1538E3C00",
            "label": "loc_142B6EF00",
            "refs": [
              {
                "addr": "0x1538e3c00",
                "name": "off_1538E3C00"
              }
            ]
          },
          {
            "addr": "142b6ef07",
            "instruction": "mov rax, [rcx]"
          },
          {
            "addr": "142b6ef0a",
            "instruction": "mov rax, [rax+10h]"
          },
          {
            "addr": "142b6ef0e",
            "instruction": "movzx edx, [rbp+510h+var_71]",
            "label": "loc_142B6EF0E"
          },
          {
            "addr": "142b6ef15",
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
            "addr": "142b6ef1b",
            "instruction": "nop"
          },
          {
            "addr": "142b6ef1c",
            "instruction": "lea rcx, [rbp+510h+var_490]"
          },
          {
            "addr": "142b6ef23",
            "instruction": "call sub_141941620",
            "refs": [
              {
                "addr": "0x141941620",
                "name": "sub_141941620"
              }
            ]
          },
          {
            "addr": "142b6ef28",
            "instruction": "test [rbp+510h+var_61], 1"
          },
          {
            "addr": "142b6ef2f",
            "instruction": "jnz loc_142B6CB47",
            "refs": [
              {
                "addr": "0x142b6cb47",
                "name": "loc_142B6CB47"
              }
            ]
          },
          {
            "addr": "142b6ef35",
            "instruction": "jmp loc_142B6F192",
            "refs": [
              {
                "addr": "0x142b6f192",
                "name": "loc_142B6F192"
              }
            ]
          },
          {
            "addr": "142b6ef3a",
            "instruction": "mov ecx, 18h",
            "label": "loc_142B6EF3A"
          },
          {
            "addr": "142b6ef3f",
            "instruction": "call sub_141320A60",
            "refs": [
              {
                "addr": "0x141320a60",
                "name": "sub_141320A60"
              }
            ]
          },
          {
            "addr": "142b6ef44",
            "instruction": "nop"
          },
          {
            "addr": "142b6ef45",
            "instruction": "jmp loc_142B6CE06",
            "label": "loc_142B6EF45",
            "refs": [
              {
                "addr": "0x142b6ce06",
                "name": "loc_142B6CE06"
              }
            ]
          },
          {
            "addr": "142b6ef4a",
            "instruction": "mov rbx, [rbp+510h+var_290]",
            "label": "loc_142B6EF4A"
          },
          {
            "addr": "142b6ef51",
            "instruction": "mov rdi, [rbp+510h+var_290+8]"
          },
          {
            "addr": "142b6ef58",
            "instruction": "cmp rdi, rbx"
          },
          {
            "addr": "142b6ef5b",
            "instruction": "jz loc_142B6F178",
            "refs": [
              {
                "addr": "0x142b6f178",
                "name": "loc_142B6F178"
              }
            ]
          },
          {
            "addr": "142b6ef61",
            "instruction": "mov r15, [r15+0C8h]"
          },
          {
            "addr": "142b6ef68",
            "instruction": "xor esi, esi"
          },
          {
            "addr": "142b6ef6a",
            "instruction": "lea r14, jpt_142B6F04A",
            "refs": [
              {
                "addr": "0x1503bde4c",
                "name": "jpt_142B6F04A"
              }
            ]
          },
          {
            "addr": "142b6ef71",
            "instruction": "jmp short loc_142B6EFAB",
            "refs": [
              {
                "addr": "0x142b6efab",
                "name": "loc_142B6EFAB"
              }
            ]
          },
          {
            "addr": "142b6ef80",
            "instruction": "mov rdi, [rbp+510h+Src]",
            "label": "loc_142B6EF80"
          },
          {
            "addr": "142b6ef87",
            "instruction": "inc rsi",
            "label": "loc_142B6EF87"
          },
          {
            "addr": "142b6ef8a",
            "instruction": "mov rax, rdi"
          },
          {
            "addr": "142b6ef8d",
            "instruction": "sub rax, rbx"
          },
          {
            "addr": "142b6ef90",
            "instruction": "sar rax, 4"
          },
          {
            "addr": "142b6ef94",
            "instruction": "mov rcx, 2E8BA2E8BA2E8BA3h"
          },
          {
            "addr": "142b6ef9e",
            "instruction": "imul rax, rcx"
          },
          {
            "addr": "142b6efa2",
            "instruction": "cmp rsi, rax"
          },
          {
            "addr": "142b6efa5",
            "instruction": "jnb loc_142B6F178",
            "refs": [
              {
                "addr": "0x142b6f178",
                "name": "loc_142B6F178"
              }
            ]
          },
          {
            "addr": "142b6efab",
            "instruction": "imul rdx, rsi, 0B0h",
            "label": "loc_142B6EFAB"
          },
          {
            "addr": "142b6efb2",
            "instruction": "add rdx, rbx; Src",
            "comments": [
              "Src"
            ]
          },
          {
            "addr": "142b6efb5",
            "instruction": "mov r8d, 0B0h; Size",
            "comments": [
              "Size"
            ]
          },
          {
            "addr": "142b6efbb",
            "instruction": "lea rcx, [rbp+510h+var_540]; void *",
            "comments": [
              "void *"
            ]
          },
          {
            "addr": "142b6efbf",
            "instruction": "call memcpy",
            "refs": [
              {
                "addr": "0x1500cbf30",
                "name": "memcpy"
              }
            ]
          },
          {
            "addr": "142b6efc4",
            "instruction": "mov rax, [rbp+510h+var_108]"
          },
          {
            "addr": "142b6efcb",
            "instruction": "mov r13, [rax+0C0h]"
          },
          {
            "addr": "142b6efd2",
            "instruction": "cmp r13, r15"
          },
          {
            "addr": "142b6efd5",
            "instruction": "jz loc_142B6F0C4",
            "refs": [
              {
                "addr": "0x142b6f0c4",
                "name": "loc_142B6F0C4"
              }
            ]
          },
          {
            "addr": "142b6efdb",
            "instruction": "mov [rbp+510h+Src], rdi"
          },
          {
            "addr": "142b6efe2",
            "instruction": "mov eax, [rbp+510h+var_498]"
          },
          {
            "addr": "142b6efe5",
            "instruction": "movzx ecx, [rbp+510h+var_530]"
          },
          {
            "addr": "142b6efe9",
            "instruction": "movzx edx, cl"
          },
          {
            "addr": "142b6efec",
            "instruction": "mov r8, [rbp+510h+var_540]"
          },
          {
            "addr": "142b6eff0",
            "instruction": "mov r9, [rbp+510h+var_538]"
          },
          {
            "addr": "142b6eff4",
            "instruction": "mov [rbp+510h+var_90], r9"
          },
          {
            "addr": "142b6effb",
            "instruction": "movzx r10d, [rbp+510h+var_516]"
          },
          {
            "addr": "142b6f000",
            "instruction": "mov r11d, [rbp+510h+var_514]"
          },
          {
            "addr": "142b6f004",
            "instruction": "mov rdi, [rbp+510h+var_528]"
          },
          {
            "addr": "142b6f008",
            "instruction": "jmp short loc_142B6F02D",
            "refs": [
              {
                "addr": "0x142b6f02d",
                "name": "loc_142B6F02D"
              }
            ]
          },
          {
            "addr": "142b6f00a",
            "instruction": "cmp [r12+18h], rdi; jumptable 0000000142B6F04A case 0",
            "label": "loc_142B6F00A",
            "comments": [
              "jumptable 0000000142B6F04A case 0"
            ]
          },
          {
            "addr": "142b6f00f",
            "instruction": "jz loc_142B6F0BD; jumptable 0000000142B6F04A case 4",
            "refs": [
              {
                "addr": "0x142b6f0bd",
                "name": "loc_142B6F0BD"
              }
            ]
          },
          {
            "addr": "142b6f015",
            "instruction": "nop word ptr [rax+rax+00000000h]"
          },
          {
            "addr": "142b6f020",
            "instruction": "add r13, 8; jumptable 0000000142B6F04A default case",
            "label": "def_142B6F04A",
            "comments": [
              "jumptable 0000000142B6F04A default case"
            ]
          },
          {
            "addr": "142b6f024",
            "instruction": "cmp r13, r15"
          },
          {
            "addr": "142b6f027",
            "instruction": "jz loc_142B6EF80",
            "refs": [
              {
                "addr": "0x142b6ef80",
                "name": "loc_142B6EF80"
              }
            ]
          },
          {
            "addr": "142b6f02d",
            "instruction": "mov r12, [r13+0]",
            "label": "loc_142B6F02D"
          },
          {
            "addr": "142b6f031",
            "instruction": "cmp [r12+0A8h], eax"
          },
          {
            "addr": "142b6f039",
            "instruction": "jnz short def_142B6F04A; jumptable 0000000142B6F04A default case",
            "refs": [
              {
                "addr": "0x142b6f020",
                "name": "def_142B6F04A"
              }
            ]
          },
          {
            "addr": "142b6f03b",
            "instruction": "cmp eax, 4; switch 5 cases",
            "comments": [
              "switch 5 cases"
            ]
          },
          {
            "addr": "142b6f03e",
            "instruction": "ja short def_142B6F04A; jumptable 0000000142B6F04A default case",
            "refs": [
              {
                "addr": "0x142b6f020",
                "name": "def_142B6F04A"
              }
            ]
          },
          {
            "addr": "142b6f040",
            "instruction": "mov r9d, eax"
          },
          {
            "addr": "142b6f043",
            "instruction": "movsxd r9, ds:(jpt_142B6F04A - 1503BDE4Ch)[r14+r9*4]",
            "refs": [
              {
                "addr": "0x1503bde4c",
                "name": "jpt_142B6F04A"
              }
            ]
          },
          {
            "addr": "142b6f047",
            "instruction": "add r9, r14"
          },
          {
            "addr": "142b6f04a",
            "instruction": "jmp r9; switch jump",
            "comments": [
              "switch jump"
            ],
            "refs": [
              {
                "addr": "0x142b6f00a",
                "name": "loc_142B6F00A"
              },
              {
                "addr": "0x142b6f04d",
                "name": "loc_142B6F04D"
              },
              {
                "addr": "0x142b6f05e",
                "name": "loc_142B6F05E"
              },
              {
                "addr": "0x142b6f086",
                "name": "loc_142B6F086"
              },
              {
                "addr": "0x142b6f0bd",
                "name": "loc_142B6F0BD"
              }
            ]
          },
          {
            "addr": "142b6f04d",
            "instruction": "cmp [r12+2Ah], r10w; jumptable 0000000142B6F04A case 1",
            "label": "loc_142B6F04D",
            "comments": [
              "jumptable 0000000142B6F04A case 1"
            ]
          },
          {
            "addr": "142b6f053",
            "instruction": "jnz short def_142B6F04A; jumptable 0000000142B6F04A default case",
            "refs": [
              {
                "addr": "0x142b6f020",
                "name": "def_142B6F04A"
              }
            ]
          },
          {
            "addr": "142b6f055",
            "instruction": "cmp [r12+2Ch], r11d"
          },
          {
            "addr": "142b6f05a",
            "instruction": "jnz short def_142B6F04A; jumptable 0000000142B6F04A default case",
            "refs": [
              {
                "addr": "0x142b6f020",
                "name": "def_142B6F04A"
              }
            ]
          },
          {
            "addr": "142b6f05c",
            "instruction": "jmp short loc_142B6F0BD; jumptable 0000000142B6F04A case 4",
            "refs": [
              {
                "addr": "0x142b6f0bd",
                "name": "loc_142B6F0BD"
              }
            ]
          },
          {
            "addr": "142b6f05e",
            "instruction": "cmp [r12+2Ah], r10w; jumptable 0000000142B6F04A case 2",
            "label": "loc_142B6F05E",
            "comments": [
              "jumptable 0000000142B6F04A case 2"
            ]
          },
          {
            "addr": "142b6f064",
            "instruction": "jnz short def_142B6F04A; jumptable 0000000142B6F04A default case",
            "refs": [
              {
                "addr": "0x142b6f020",
                "name": "def_142B6F04A"
              }
            ]
          },
          {
            "addr": "142b6f066",
            "instruction": "movdqu xmm0, xmmword ptr [r12+30h]"
          },
          {
            "addr": "142b6f06d",
            "instruction": "movdqu xmm1, [rbp+510h+var_510]"
          },
          {
            "addr": "142b6f072",
            "instruction": "pcmpeqb xmm1, xmm0"
          },
          {
            "addr": "142b6f076",
            "instruction": "pmovmskb r9d, xmm1"
          },
          {
            "addr": "142b6f07b",
            "instruction": "cmp r9d, 0FFFFh"
          },
          {
            "addr": "142b6f082",
            "instruction": "jnz short def_142B6F04A; jumptable 0000000142B6F04A default case",
            "refs": [
              {
                "addr": "0x142b6f020",
                "name": "def_142B6F04A"
              }
            ]
          },
          {
            "addr": "142b6f084",
            "instruction": "jmp short loc_142B6F0BD; jumptable 0000000142B6F04A case 4",
            "refs": [
              {
                "addr": "0x142b6f0bd",
                "name": "loc_142B6F0BD"
              }
            ]
          },
          {
            "addr": "142b6f086",
            "instruction": "cmp [r12+10h], cl; jumptable 0000000142B6F04A case 3",
            "label": "loc_142B6F086",
            "comments": [
              "jumptable 0000000142B6F04A case 3"
            ]
          },
          {
            "addr": "142b6f08b",
            "instruction": "jnz short def_142B6F04A; jumptable 0000000142B6F04A default case",
            "refs": [
              {
                "addr": "0x142b6f020",
                "name": "def_142B6F04A"
              }
            ]
          },
          {
            "addr": "142b6f08d",
            "instruction": "cmp edx, 1"
          },
          {
            "addr": "142b6f090",
            "instruction": "jg short loc_142B6F09C",
            "refs": [
              {
                "addr": "0x142b6f09c",
                "name": "loc_142B6F09C"
              }
            ]
          },
          {
            "addr": "142b6f092",
            "instruction": "jnz short loc_142B6F0BD; jumptable 0000000142B6F04A case 4",
            "refs": [
              {
                "addr": "0x142b6f0bd",
                "name": "loc_142B6F0BD"
              }
            ]
          },
          {
            "addr": "142b6f094",
            "instruction": "cmp [r12], r8"
          },
          {
            "addr": "142b6f098",
            "instruction": "jnz short def_142B6F04A; jumptable 0000000142B6F04A default case",
            "refs": [
              {
                "addr": "0x142b6f020",
                "name": "def_142B6F04A"
              }
            ]
          },
          {
            "addr": "142b6f09a",
            "instruction": "jmp short loc_142B6F0BD; jumptable 0000000142B6F04A case 4",
            "refs": [
              {
                "addr": "0x142b6f0bd",
                "name": "loc_142B6F0BD"
              }
            ]
          },
          {
            "addr": "142b6f09c",
            "instruction": "cmp edx, 2",
            "label": "loc_142B6F09C"
          },
          {
            "addr": "142b6f09f",
            "instruction": "jnz short loc_142B6F0BD; jumptable 0000000142B6F04A case 4",
            "refs": [
              {
                "addr": "0x142b6f0bd",
                "name": "loc_142B6F0BD"
              }
            ]
          },
          {
            "addr": "142b6f0a1",
            "instruction": "cmp [r12], r8"
          },
          {
            "addr": "142b6f0a5",
            "instruction": "jnz def_142B6F04A; jumptable 0000000142B6F04A default case",
            "refs": [
              {
                "addr": "0x142b6f020",
                "name": "def_142B6F04A"
              }
            ]
          },
          {
            "addr": "142b6f0ab",
            "instruction": "mov r9, [rbp+510h+var_90]"
          },
          {
            "addr": "142b6f0b2",
            "instruction": "cmp [r12+8], r9"
          },
          {
            "addr": "142b6f0b7",
            "instruction": "jnz def_142B6F04A; jumptable 0000000142B6F04A default case",
            "refs": [
              {
                "addr": "0x142b6f020",
                "name": "def_142B6F04A"
              }
            ]
          },
          {
            "addr": "142b6f0bd",
            "instruction": "mov rdi, [rbp+510h+Src]; jumptable 0000000142B6F04A case 4",
            "label": "loc_142B6F0BD",
            "comments": [
              "jumptable 0000000142B6F04A case 4"
            ]
          },
          {
            "addr": "142b6f0c4",
            "instruction": "cmp r13, r15",
            "label": "loc_142B6F0C4"
          },
          {
            "addr": "142b6f0c7",
            "instruction": "jz loc_142B6EF87",
            "refs": [
              {
                "addr": "0x142b6ef87",
                "name": "loc_142B6EF87"
              }
            ]
          },
          {
            "addr": "142b6f0cd",
            "instruction": "add r13, 8"
          },
          {
            "addr": "142b6f0d1",
            "instruction": "cmp r13, r15"
          },
          {
            "addr": "142b6f0d4",
            "instruction": "jnz short loc_142B6F0E9",
            "refs": [
              {
                "addr": "0x142b6f0e9",
                "name": "loc_142B6F0E9"
              }
            ]
          },
          {
            "addr": "142b6f0d6",
            "instruction": "jmp short loc_142B6F12E",
            "refs": [
              {
                "addr": "0x142b6f12e",
                "name": "loc_142B6F12E"
              }
            ]
          },
          {
            "addr": "142b6f0e0",
            "instruction": "add r13, 8",
            "label": "loc_142B6F0E0"
          },
          {
            "addr": "142b6f0e4",
            "instruction": "cmp r13, r15"
          },
          {
            "addr": "142b6f0e7",
            "instruction": "jz short loc_142B6F120",
            "refs": [
              {
                "addr": "0x142b6f120",
                "name": "loc_142B6F120"
              }
            ]
          },
          {
            "addr": "142b6f0e9",
            "instruction": "mov rbx, [r13-8]",
            "label": "loc_142B6F0E9"
          },
          {
            "addr": "142b6f0ed",
            "instruction": "mov rax, [r13+0]"
          },
          {
            "addr": "142b6f0f1",
            "instruction": "mov qword ptr [r13+0], 0"
          },
          {
            "addr": "142b6f0f9",
            "instruction": "mov [r13-8], rax"
          },
          {
            "addr": "142b6f0fd",
            "instruction": "test rbx, rbx"
          },
          {
            "addr": "142b6f100",
            "instruction": "jz short loc_142B6F0E0",
            "refs": [
              {
                "addr": "0x142b6f0e0",
                "name": "loc_142B6F0E0"
              }
            ]
          },
          {
            "addr": "142b6f102",
            "instruction": "mov rcx, rbx"
          },
          {
            "addr": "142b6f105",
            "instruction": "call sub_142B8CF80",
            "refs": [
              {
                "addr": "0x142b8cf80",
                "name": "sub_142B8CF80"
              }
            ]
          },
          {
            "addr": "142b6f10a",
            "instruction": "mov edx, 1E0h"
          },
          {
            "addr": "142b6f10f",
            "instruction": "mov rcx, rbx"
          },
          {
            "addr": "142b6f112",
            "instruction": "call sub_1500BAE10",
            "refs": [
              {
                "addr": "0x1500bae10",
                "name": "sub_1500BAE10"
              }
            ]
          },
          {
            "addr": "142b6f117",
            "instruction": "jmp short loc_142B6F0E0",
            "refs": [
              {
                "addr": "0x142b6f0e0",
                "name": "loc_142B6F0E0"
              }
            ]
          },
          {
            "addr": "142b6f120",
            "instruction": "mov rax, [rbp+510h+var_108]",
            "label": "loc_142B6F120"
          },
          {
            "addr": "142b6f127",
            "instruction": "mov r15, [rax+0C8h]"
          },
          {
            "addr": "142b6f12e",
            "instruction": "mov rbx, [r15-8]",
            "label": "loc_142B6F12E"
          },
          {
            "addr": "142b6f132",
            "instruction": "test rbx, rbx"
          },
          {
            "addr": "142b6f135",
            "instruction": "mov rdi, [rbp+510h+var_108]"
          },
          {
            "addr": "142b6f13c",
            "instruction": "jz short loc_142B6F15A",
            "refs": [
              {
                "addr": "0x142b6f15a",
                "name": "loc_142B6F15A"
              }
            ]
          },
          {
            "addr": "142b6f13e",
            "instruction": "mov rcx, rbx"
          }
        ],
        "stack_frame": [
          {
            "name": "var_5E8",
            "offset": "0x150",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_580",
            "offset": "0x1b8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "Reserved",
            "offset": "0x1c8",
            "size": "0x8",
            "type": "uintptr_t"
          },
          {
            "name": "var_568",
            "offset": "0x1d0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_560",
            "offset": "0x1d8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_558",
            "offset": "0x1e0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_550",
            "offset": "0x1e8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_548",
            "offset": "0x1f0",
            "size": "0x4",
            "type": "_DWORD"
          },
          {
            "name": "var_540",
            "offset": "0x1f8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_538",
            "offset": "0x200",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_530",
            "offset": "0x208",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_528",
            "offset": "0x210",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_516",
            "offset": "0x222",
            "size": "0x2",
            "type": "_WORD"
          },
          {
            "name": "var_514",
            "offset": "0x224",
            "size": "0x4",
            "type": "_DWORD"
          },
          {
            "name": "var_510",
            "offset": "0x228",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_498",
            "offset": "0x2a0",
            "size": "0x4",
            "type": "_DWORD"
          },
          {
            "name": "var_490",
            "offset": "0x2a8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_488",
            "offset": "0x2b0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_480",
            "offset": "0x2b8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_470",
            "offset": "0x2c8",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_468",
            "offset": "0x2d0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_460",
            "offset": "0x2d8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_458",
            "offset": "0x2e0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_450",
            "offset": "0x2e8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_448",
            "offset": "0x2f0",
            "size": "0x4",
            "type": "_DWORD"
          },
          {
            "name": "var_440",
            "offset": "0x2f8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_438",
            "offset": "0x300",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_430",
            "offset": "0x308",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_428",
            "offset": "0x310",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_420",
            "offset": "0x318",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_418",
            "offset": "0x320",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_410",
            "offset": "0x328",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_400",
            "offset": "0x338",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_3F0",
            "offset": "0x348",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_3E0",
            "offset": "0x358",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_3D0",
            "offset": "0x368",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_3C8",
            "offset": "0x370",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_3C0",
            "offset": "0x378",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_3B8",
            "offset": "0x380",
            "size": "0x18",
            "type": "char[24]"
          },
          {
            "name": "var_3A0",
            "offset": "0x398",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_398",
            "offset": "0x3a0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_390",
            "offset": "0x3a8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_388",
            "offset": "0x3b0",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_380",
            "offset": "0x3b8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_378",
            "offset": "0x3c0",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_368",
            "offset": "0x3d0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_360",
            "offset": "0x3d8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_358",
            "offset": "0x3e0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_350",
            "offset": "0x3e8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_348",
            "offset": "0x3f0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_340",
            "offset": "0x3f8",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_338",
            "offset": "0x400",
            "size": "0x8",
            "type": "char[8]"
          },
          {
            "name": "var_330",
            "offset": "0x408",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_320",
            "offset": "0x418",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_318",
            "offset": "0x420",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_310",
            "offset": "0x428",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_308",
            "offset": "0x430",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_300",
            "offset": "0x438",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2F8",
            "offset": "0x440",
            "size": "0x8",
            "type": "_Mtx_t"
          },
          {
            "name": "var_2F0",
            "offset": "0x448",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_2E0",
            "offset": "0x458",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_2C8",
            "offset": "0x470",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2C0",
            "offset": "0x478",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_2B0",
            "offset": "0x488",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_2A8",
            "offset": "0x490",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2A0",
            "offset": "0x498",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_298",
            "offset": "0x4a0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_290",
            "offset": "0x4a8",
            "size": "0x10",
            "type": "void *[2]"
          },
          {
            "name": "var_280",
            "offset": "0x4b8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_270",
            "offset": "0x4c8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_260",
            "offset": "0x4d8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_250",
            "offset": "0x4e8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_240",
            "offset": "0x4f8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_230",
            "offset": "0x508",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "SRWLock",
            "offset": "0x518",
            "size": "0x10",
            "type": "PSRWLOCK[2]"
          },
          {
            "name": "var_210",
            "offset": "0x528",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_200",
            "offset": "0x538",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_1F0",
            "offset": "0x548",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_1E0",
            "offset": "0x558",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_1D0",
            "offset": "0x568",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_170",
            "offset": "0x5c8",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_168",
            "offset": "0x5d0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_160",
            "offset": "0x5d8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_150",
            "offset": "0x5e8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_140",
            "offset": "0x5f8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_128",
            "offset": "0x610",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_120",
            "offset": "0x618",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_110",
            "offset": "0x628",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_108",
            "offset": "0x630",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_100",
            "offset": "0x638",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_F8",
            "offset": "0x640",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_F0",
            "offset": "0x648",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_E0",
            "offset": "0x658",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_D0",
            "offset": "0x668",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_C0",
            "offset": "0x678",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_B0",
            "offset": "0x688",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_9C",
            "offset": "0x69c",
            "size": "0x4",
            "type": "_DWORD"
          },
          {
            "name": "var_98",
            "offset": "0x6a0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_90",
            "offset": "0x6a8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_84",
            "offset": "0x6b4",
            "size": "0x4",
            "type": "_DWORD"
          },
          {
            "name": "var_80",
            "offset": "0x6b8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_72",
            "offset": "0x6c6",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_71",
            "offset": "0x6c7",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "Src",
            "offset": "0x6c8",
            "size": "0x8",
            "type": "void *"
          },
          {
            "name": "var_61",
            "offset": "0x6d7",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_60",
            "offset": "0x6d8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_50",
            "offset": "0x6e8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "__saved_registers",
            "offset": "0x738",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "__return_address",
            "offset": "0x740",
            "size": "0x8",
            "type": "_UNKNOWN *"
          },
          {
            "name": "arg_8",
            "offset": "0x750",
            "size": "0x8",
            "type": "_QWORD"
          }
        ],
        "return_type": "int",
        "arguments": [
          {
            "name": "arg0",
            "type": "__int64 *"
          },
          {
            "name": "arg1",
            "type": "__m128i *"
          }
        ]
      },
      "instruction_count": 300,
      "total_instructions": null,
      "cursor": {
        "next": 2100
      }
    },
    {
      "addr": "0x142B6C910",
      "asm": {
        "name": "sub_142B6C910",
        "start_ea": "0x142b6c910",
        "segment": ".text",
        "lines": [
          {
            "addr": "142b6f141",
            "instruction": "call sub_142B8CF80",
            "refs": [
              {
                "addr": "0x142b8cf80",
                "name": "sub_142B8CF80"
              }
            ]
          },
          {
            "addr": "142b6f146",
            "instruction": "mov edx, 1E0h"
          },
          {
            "addr": "142b6f14b",
            "instruction": "mov rcx, rbx"
          },
          {
            "addr": "142b6f14e",
            "instruction": "call sub_1500BAE10",
            "refs": [
              {
                "addr": "0x1500bae10",
                "name": "sub_1500BAE10"
              }
            ]
          },
          {
            "addr": "142b6f153",
            "instruction": "mov r15, [rdi+0C8h]"
          },
          {
            "addr": "142b6f15a",
            "instruction": "add r15, 0FFFFFFFFFFFFFFF8h",
            "label": "loc_142B6F15A"
          },
          {
            "addr": "142b6f15e",
            "instruction": "mov [rdi+0C8h], r15"
          },
          {
            "addr": "142b6f165",
            "instruction": "mov rbx, [rbp+510h+var_290]"
          },
          {
            "addr": "142b6f16c",
            "instruction": "mov rdi, [rbp+510h+var_290+8]"
          },
          {
            "addr": "142b6f173",
            "instruction": "jmp loc_142B6EF87",
            "refs": [
              {
                "addr": "0x142b6ef87",
                "name": "loc_142B6EF87"
              }
            ]
          },
          {
            "addr": "142b6f178",
            "instruction": "movdqu xmm0, cs:xmmword_1539AF368",
            "label": "loc_142B6F178",
            "refs": [
              {
                "addr": "0x1539af368",
                "name": "xmmword_1539AF368"
              }
            ]
          },
          {
            "addr": "142b6f180",
            "instruction": "mov rax, [rbp+510h+var_168]"
          },
          {
            "addr": "142b6f187",
            "instruction": "movdqu xmmword ptr [rax], xmm0"
          },
          {
            "addr": "142b6f18b",
            "instruction": "test rbx, rbx"
          },
          {
            "addr": "142b6f18e",
            "instruction": "jnz short loc_142B6F1AF",
            "refs": [
              {
                "addr": "0x142b6f1af",
                "name": "loc_142B6F1AF"
              }
            ]
          },
          {
            "addr": "142b6f190",
            "instruction": "jmp short loc_142B6F1E2",
            "refs": [
              {
                "addr": "0x142b6f1e2",
                "name": "loc_142B6F1E2"
              }
            ]
          },
          {
            "addr": "142b6f192",
            "instruction": "movups xmm0, cs:xmmword_1539AF020",
            "label": "loc_142B6F192",
            "refs": [
              {
                "addr": "0x1539af020",
                "name": "xmmword_1539AF020"
              }
            ]
          },
          {
            "addr": "142b6f199",
            "instruction": "mov rax, [rbp+510h+var_168]"
          },
          {
            "addr": "142b6f1a0",
            "instruction": "movups xmmword ptr [rax], xmm0"
          },
          {
            "addr": "142b6f1a3",
            "instruction": "mov rbx, [rbp+510h+var_290]"
          },
          {
            "addr": "142b6f1aa",
            "instruction": "test rbx, rbx"
          },
          {
            "addr": "142b6f1ad",
            "instruction": "jz short loc_142B6F1E2",
            "refs": [
              {
                "addr": "0x142b6f1e2",
                "name": "loc_142B6F1E2"
              }
            ]
          },
          {
            "addr": "142b6f1af",
            "instruction": "mov rdx, [rbp+510h+var_280]",
            "label": "loc_142B6F1AF"
          },
          {
            "addr": "142b6f1b6",
            "instruction": "sub rdx, rbx"
          },
          {
            "addr": "142b6f1b9",
            "instruction": "cmp rdx, 1000h"
          },
          {
            "addr": "142b6f1c0",
            "instruction": "jb short loc_142B6F1DA",
            "refs": [
              {
                "addr": "0x142b6f1da",
                "name": "loc_142B6F1DA"
              }
            ]
          },
          {
            "addr": "142b6f1c2",
            "instruction": "mov rax, [rbx-8]"
          },
          {
            "addr": "142b6f1c6",
            "instruction": "add rbx, 0FFFFFFFFFFFFFFF8h"
          },
          {
            "addr": "142b6f1ca",
            "instruction": "sub rbx, rax"
          },
          {
            "addr": "142b6f1cd",
            "instruction": "cmp rbx, 20h ; ' '"
          },
          {
            "addr": "142b6f1d1",
            "instruction": "jnb short loc_142B6F239",
            "refs": [
              {
                "addr": "0x142b6f239",
                "name": "loc_142B6F239"
              }
            ]
          },
          {
            "addr": "142b6f1d3",
            "instruction": "add rdx, 27h ; '''"
          },
          {
            "addr": "142b6f1d7",
            "instruction": "mov rbx, rax"
          },
          {
            "addr": "142b6f1da",
            "instruction": "mov rcx, rbx",
            "label": "loc_142B6F1DA"
          },
          {
            "addr": "142b6f1dd",
            "instruction": "call sub_1500BAE10",
            "refs": [
              {
                "addr": "0x1500bae10",
                "name": "sub_1500BAE10"
              }
            ]
          },
          {
            "addr": "142b6f1e2",
            "instruction": "lea rcx, [rbp+510h+var_338]",
            "label": "loc_142B6F1E2"
          },
          {
            "addr": "142b6f1e9",
            "instruction": "call sub_1431B5990",
            "refs": [
              {
                "addr": "0x1431b5990",
                "name": "sub_1431B5990"
              }
            ]
          },
          {
            "addr": "142b6f1ee",
            "instruction": "mov rcx, qword ptr [rbp+510h+var_330+8]"
          },
          {
            "addr": "142b6f1f5",
            "instruction": "test rcx, rcx"
          },
          {
            "addr": "142b6f1f8",
            "instruction": "jz short loc_142B6F20D",
            "refs": [
              {
                "addr": "0x142b6f20d",
                "name": "loc_142B6F20D"
              }
            ]
          },
          {
            "addr": "142b6f1fa",
            "instruction": "lock dec dword ptr [rcx+0Ch]"
          },
          {
            "addr": "142b6f1fe",
            "instruction": "jnz short loc_142B6F20D",
            "refs": [
              {
                "addr": "0x142b6f20d",
                "name": "loc_142B6F20D"
              }
            ]
          },
          {
            "addr": "142b6f200",
            "instruction": "mov rax, [rcx]"
          },
          {
            "addr": "142b6f203",
            "instruction": "mov rax, [rax+8]"
          },
          {
            "addr": "142b6f207",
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
            "addr": "142b6f20d",
            "instruction": "mov rcx, [rbp+510h+var_2F8]; _Mtx_t",
            "label": "loc_142B6F20D",
            "comments": [
              "_Mtx_t"
            ]
          },
          {
            "addr": "142b6f214",
            "instruction": "call _Mtx_unlock",
            "refs": [
              {
                "addr": "0x1500caaa0",
                "name": "_Mtx_unlock"
              }
            ]
          },
          {
            "addr": "142b6f219",
            "instruction": "movaps xmm6, [rbp+510h+var_50]",
            "label": "loc_142B6F219"
          },
          {
            "addr": "142b6f220",
            "instruction": "add rsp, 558h"
          },
          {
            "addr": "142b6f227",
            "instruction": "pop rbx"
          },
          {
            "addr": "142b6f228",
            "instruction": "pop rdi"
          },
          {
            "addr": "142b6f229",
            "instruction": "pop rsi"
          },
          {
            "addr": "142b6f22a",
            "instruction": "pop r12"
          },
          {
            "addr": "142b6f22c",
            "instruction": "pop r13"
          },
          {
            "addr": "142b6f22e",
            "instruction": "pop r14"
          },
          {
            "addr": "142b6f230",
            "instruction": "pop r15"
          },
          {
            "addr": "142b6f232",
            "instruction": "pop rbp"
          },
          {
            "addr": "142b6f233",
            "instruction": "retn"
          },
          {
            "addr": "142b6f234",
            "instruction": "call sub_1408ADBD0",
            "label": "loc_142B6F234",
            "refs": [
              {
                "addr": "0x1408adbd0",
                "name": "sub_1408ADBD0"
              }
            ]
          },
          {
            "addr": "142b6f239",
            "instruction": "mov [rsp+590h+Reserved], 0; Reserved",
            "label": "loc_142B6F239",
            "comments": [
              "Reserved"
            ]
          },
          {
            "addr": "142b6f242",
            "instruction": "xor ecx, ecx; Expression",
            "comments": [
              "Expression"
            ]
          },
          {
            "addr": "142b6f244",
            "instruction": "xor edx, edx; FunctionName",
            "comments": [
              "FunctionName"
            ]
          },
          {
            "addr": "142b6f246",
            "instruction": "xor r8d, r8d; FileName",
            "comments": [
              "FileName"
            ]
          },
          {
            "addr": "142b6f249",
            "instruction": "xor r9d, r9d; LineNo",
            "comments": [
              "LineNo"
            ]
          },
          {
            "addr": "142b6f24c",
            "instruction": "call cs:_invoke_watson",
            "refs": [
              {
                "addr": "0x150cce8d0",
                "name": "_invoke_watson"
              }
            ]
          },
          {
            "addr": "142b6f253",
            "instruction": "call sub_1408AA080",
            "label": "loc_142B6F253",
            "refs": [
              {
                "addr": "0x1408aa080",
                "name": "sub_1408AA080"
              }
            ]
          },
          {
            "addr": "142b6f259",
            "instruction": "call sub_1408AA080",
            "label": "loc_142B6F259",
            "refs": [
              {
                "addr": "0x1408aa080",
                "name": "sub_1408AA080"
              }
            ]
          },
          {
            "addr": "142b6f25f",
            "instruction": "mov ecx, 5; int",
            "label": "loc_142B6F25F",
            "comments": [
              "int"
            ]
          },
          {
            "addr": "142b6f264",
            "instruction": "call ?_Throw_Cpp_error@std@@YAXH@Z; std::_Throw_Cpp_error(int)",
            "refs": [
              {
                "addr": "0x1500caa90",
                "name": "?_Throw_Cpp_error@std@@YAXH@Z"
              }
            ]
          },
          {
            "addr": "142b6f269",
            "instruction": "nop"
          },
          {
            "addr": "142b6f26a",
            "instruction": "mov dword ptr [r15+0BCh], 7FFFFFFEh",
            "label": "loc_142B6F26A"
          },
          {
            "addr": "142b6f275",
            "instruction": "mov ecx, 6; int",
            "comments": [
              "int"
            ]
          },
          {
            "addr": "142b6f27a",
            "instruction": "call ?_Throw_Cpp_error@std@@YAXH@Z; std::_Throw_Cpp_error(int)",
            "refs": [
              {
                "addr": "0x1500caa90",
                "name": "?_Throw_Cpp_error@std@@YAXH@Z"
              }
            ]
          },
          {
            "addr": "142b6f27f",
            "instruction": "nop"
          },
          {
            "addr": "142b6f280",
            "instruction": "int 3; Trap to Debugger",
            "label": "loc_142B6F280",
            "comments": [
              "Trap to Debugger"
            ]
          },
          {
            "addr": "142b6f290",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_142B6F290"
          },
          {
            "addr": "142b6f295",
            "instruction": "push rbp"
          },
          {
            "addr": "142b6f296",
            "instruction": "push r15"
          },
          {
            "addr": "142b6f298",
            "instruction": "push r14"
          },
          {
            "addr": "142b6f29a",
            "instruction": "push r13"
          },
          {
            "addr": "142b6f29c",
            "instruction": "push r12"
          },
          {
            "addr": "142b6f29e",
            "instruction": "push rsi"
          },
          {
            "addr": "142b6f29f",
            "instruction": "push rdi"
          },
          {
            "addr": "142b6f2a0",
            "instruction": "push rbx"
          },
          {
            "addr": "142b6f2a1",
            "instruction": "sub rsp, 68h"
          },
          {
            "addr": "142b6f2a5",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "142b6f2ac",
            "instruction": "movaps [rsp+0A0h+var_50], xmm6"
          },
          {
            "addr": "142b6f2b1",
            "instruction": "lea rcx, [rbp+510h+var_270]"
          },
          {
            "addr": "142b6f2b8",
            "instruction": "call sub_1408BBFE0",
            "refs": [
              {
                "addr": "0x1408bbfe0",
                "name": "sub_1408BBFE0"
              }
            ]
          },
          {
            "addr": "142b6f2bd",
            "instruction": "movaps xmm6, [rsp+0A0h+var_50]"
          },
          {
            "addr": "142b6f2c2",
            "instruction": "add rsp, 68h"
          },
          {
            "addr": "142b6f2c6",
            "instruction": "pop rbx"
          },
          {
            "addr": "142b6f2c7",
            "instruction": "pop rdi"
          },
          {
            "addr": "142b6f2c8",
            "instruction": "pop rsi"
          },
          {
            "addr": "142b6f2c9",
            "instruction": "pop r12"
          },
          {
            "addr": "142b6f2cb",
            "instruction": "pop r13"
          },
          {
            "addr": "142b6f2cd",
            "instruction": "pop r14"
          },
          {
            "addr": "142b6f2cf",
            "instruction": "pop r15"
          },
          {
            "addr": "142b6f2d1",
            "instruction": "pop rbp"
          },
          {
            "addr": "142b6f2d2",
            "instruction": "retn"
          },
          {
            "addr": "142b6f2e0",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_142B6F2E0"
          },
          {
            "addr": "142b6f2e5",
            "instruction": "push rbp"
          },
          {
            "addr": "142b6f2e6",
            "instruction": "push r15"
          },
          {
            "addr": "142b6f2e8",
            "instruction": "push r14"
          },
          {
            "addr": "142b6f2ea",
            "instruction": "push r13"
          },
          {
            "addr": "142b6f2ec",
            "instruction": "push r12"
          },
          {
            "addr": "142b6f2ee",
            "instruction": "push rsi"
          },
          {
            "addr": "142b6f2ef",
            "instruction": "push rdi"
          },
          {
            "addr": "142b6f2f0",
            "instruction": "push rbx"
          },
          {
            "addr": "142b6f2f1",
            "instruction": "sub rsp, 68h"
          },
          {
            "addr": "142b6f2f5",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "142b6f2fc",
            "instruction": "movaps [rsp+0A0h+var_50], xmm6"
          },
          {
            "addr": "142b6f301",
            "instruction": "lea rcx, [rbp+510h+SRWLock]"
          },
          {
            "addr": "142b6f308",
            "instruction": "call sub_1408ADF50",
            "refs": [
              {
                "addr": "0x1408adf50",
                "name": "sub_1408ADF50"
              }
            ]
          },
          {
            "addr": "142b6f30d",
            "instruction": "movaps xmm6, [rsp+0A0h+var_50]"
          },
          {
            "addr": "142b6f312",
            "instruction": "add rsp, 68h"
          },
          {
            "addr": "142b6f316",
            "instruction": "pop rbx"
          },
          {
            "addr": "142b6f317",
            "instruction": "pop rdi"
          },
          {
            "addr": "142b6f318",
            "instruction": "pop rsi"
          },
          {
            "addr": "142b6f319",
            "instruction": "pop r12"
          },
          {
            "addr": "142b6f31b",
            "instruction": "pop r13"
          },
          {
            "addr": "142b6f31d",
            "instruction": "pop r14"
          },
          {
            "addr": "142b6f31f",
            "instruction": "pop r15"
          },
          {
            "addr": "142b6f321",
            "instruction": "pop rbp"
          },
          {
            "addr": "142b6f322",
            "instruction": "retn"
          },
          {
            "addr": "142b6f330",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_142B6F330"
          },
          {
            "addr": "142b6f335",
            "instruction": "push rbp"
          },
          {
            "addr": "142b6f336",
            "instruction": "push r15"
          },
          {
            "addr": "142b6f338",
            "instruction": "push r14"
          },
          {
            "addr": "142b6f33a",
            "instruction": "push r13"
          },
          {
            "addr": "142b6f33c",
            "instruction": "push r12"
          },
          {
            "addr": "142b6f33e",
            "instruction": "push rsi"
          },
          {
            "addr": "142b6f33f",
            "instruction": "push rdi"
          },
          {
            "addr": "142b6f340",
            "instruction": "push rbx"
          },
          {
            "addr": "142b6f341",
            "instruction": "sub rsp, 68h"
          },
          {
            "addr": "142b6f345",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "142b6f34c",
            "instruction": "movaps [rsp+0A0h+var_50], xmm6"
          },
          {
            "addr": "142b6f351",
            "instruction": "lea rcx, [rbp+510h+SRWLock]"
          },
          {
            "addr": "142b6f358",
            "instruction": "call sub_14002AF30",
            "refs": [
              {
                "addr": "0x14002af30",
                "name": "sub_14002AF30"
              }
            ]
          },
          {
            "addr": "142b6f35d",
            "instruction": "movaps xmm6, [rsp+0A0h+var_50]"
          },
          {
            "addr": "142b6f362",
            "instruction": "add rsp, 68h"
          },
          {
            "addr": "142b6f366",
            "instruction": "pop rbx"
          },
          {
            "addr": "142b6f367",
            "instruction": "pop rdi"
          },
          {
            "addr": "142b6f368",
            "instruction": "pop rsi"
          },
          {
            "addr": "142b6f369",
            "instruction": "pop r12"
          },
          {
            "addr": "142b6f36b",
            "instruction": "pop r13"
          },
          {
            "addr": "142b6f36d",
            "instruction": "pop r14"
          },
          {
            "addr": "142b6f36f",
            "instruction": "pop r15"
          },
          {
            "addr": "142b6f371",
            "instruction": "pop rbp"
          },
          {
            "addr": "142b6f372",
            "instruction": "retn"
          },
          {
            "addr": "142b6f380",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_142B6F380"
          },
          {
            "addr": "142b6f385",
            "instruction": "push rbp"
          },
          {
            "addr": "142b6f386",
            "instruction": "push r15"
          },
          {
            "addr": "142b6f388",
            "instruction": "push r14"
          },
          {
            "addr": "142b6f38a",
            "instruction": "push r13"
          },
          {
            "addr": "142b6f38c",
            "instruction": "push r12"
          },
          {
            "addr": "142b6f38e",
            "instruction": "push rsi"
          },
          {
            "addr": "142b6f38f",
            "instruction": "push rdi"
          },
          {
            "addr": "142b6f390",
            "instruction": "push rbx"
          },
          {
            "addr": "142b6f391",
            "instruction": "sub rsp, 68h"
          },
          {
            "addr": "142b6f395",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "142b6f39c",
            "instruction": "movaps [rsp+0A0h+var_50], xmm6"
          },
          {
            "addr": "142b6f3a1",
            "instruction": "lea rcx, [rbp+510h+SRWLock]"
          },
          {
            "addr": "142b6f3a8",
            "instruction": "call sub_1408D8540",
            "refs": [
              {
                "addr": "0x1408d8540",
                "name": "sub_1408D8540"
              }
            ]
          },
          {
            "addr": "142b6f3ad",
            "instruction": "movaps xmm6, [rsp+0A0h+var_50]"
          },
          {
            "addr": "142b6f3b2",
            "instruction": "add rsp, 68h"
          },
          {
            "addr": "142b6f3b6",
            "instruction": "pop rbx"
          },
          {
            "addr": "142b6f3b7",
            "instruction": "pop rdi"
          },
          {
            "addr": "142b6f3b8",
            "instruction": "pop rsi"
          },
          {
            "addr": "142b6f3b9",
            "instruction": "pop r12"
          },
          {
            "addr": "142b6f3bb",
            "instruction": "pop r13"
          },
          {
            "addr": "142b6f3bd",
            "instruction": "pop r14"
          },
          {
            "addr": "142b6f3bf",
            "instruction": "pop r15"
          },
          {
            "addr": "142b6f3c1",
            "instruction": "pop rbp"
          },
          {
            "addr": "142b6f3c2",
            "instruction": "retn"
          },
          {
            "addr": "142b6f3d0",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_142B6F3D0"
          },
          {
            "addr": "142b6f3d5",
            "instruction": "push rbp"
          },
          {
            "addr": "142b6f3d6",
            "instruction": "push r15"
          },
          {
            "addr": "142b6f3d8",
            "instruction": "push r14"
          },
          {
            "addr": "142b6f3da",
            "instruction": "push r13"
          },
          {
            "addr": "142b6f3dc",
            "instruction": "push r12"
          },
          {
            "addr": "142b6f3de",
            "instruction": "push rsi"
          },
          {
            "addr": "142b6f3df",
            "instruction": "push rdi"
          },
          {
            "addr": "142b6f3e0",
            "instruction": "push rbx"
          },
          {
            "addr": "142b6f3e1",
            "instruction": "sub rsp, 68h"
          },
          {
            "addr": "142b6f3e5",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "142b6f3ec",
            "instruction": "movaps [rsp+0A0h+var_50], xmm6"
          },
          {
            "addr": "142b6f3f1",
            "instruction": "lea rcx, [rbp+510h+var_210]"
          },
          {
            "addr": "142b6f3f8",
            "instruction": "call sub_1408D8440",
            "refs": [
              {
                "addr": "0x1408d8440",
                "name": "sub_1408D8440"
              }
            ]
          },
          {
            "addr": "142b6f3fd",
            "instruction": "movaps xmm6, [rsp+0A0h+var_50]"
          },
          {
            "addr": "142b6f402",
            "instruction": "add rsp, 68h"
          },
          {
            "addr": "142b6f406",
            "instruction": "pop rbx"
          },
          {
            "addr": "142b6f407",
            "instruction": "pop rdi"
          },
          {
            "addr": "142b6f408",
            "instruction": "pop rsi"
          },
          {
            "addr": "142b6f409",
            "instruction": "pop r12"
          },
          {
            "addr": "142b6f40b",
            "instruction": "pop r13"
          },
          {
            "addr": "142b6f40d",
            "instruction": "pop r14"
          },
          {
            "addr": "142b6f40f",
            "instruction": "pop r15"
          },
          {
            "addr": "142b6f411",
            "instruction": "pop rbp"
          },
          {
            "addr": "142b6f412",
            "instruction": "retn"
          },
          {
            "addr": "142b6f420",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_142B6F420"
          },
          {
            "addr": "142b6f425",
            "instruction": "push rbp"
          },
          {
            "addr": "142b6f426",
            "instruction": "push r15"
          },
          {
            "addr": "142b6f428",
            "instruction": "push r14"
          },
          {
            "addr": "142b6f42a",
            "instruction": "push r13"
          },
          {
            "addr": "142b6f42c",
            "instruction": "push r12"
          },
          {
            "addr": "142b6f42e",
            "instruction": "push rsi"
          },
          {
            "addr": "142b6f42f",
            "instruction": "push rdi"
          },
          {
            "addr": "142b6f430",
            "instruction": "push rbx"
          },
          {
            "addr": "142b6f431",
            "instruction": "sub rsp, 68h"
          },
          {
            "addr": "142b6f435",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "142b6f43c",
            "instruction": "movaps [rsp+0A0h+var_50], xmm6"
          },
          {
            "addr": "142b6f441",
            "instruction": "lea rcx, [rbp+510h+var_150]"
          },
          {
            "addr": "142b6f448",
            "instruction": "call sub_14002AF30",
            "refs": [
              {
                "addr": "0x14002af30",
                "name": "sub_14002AF30"
              }
            ]
          },
          {
            "addr": "142b6f44d",
            "instruction": "movaps xmm6, [rsp+0A0h+var_50]"
          },
          {
            "addr": "142b6f452",
            "instruction": "add rsp, 68h"
          },
          {
            "addr": "142b6f456",
            "instruction": "pop rbx"
          },
          {
            "addr": "142b6f457",
            "instruction": "pop rdi"
          },
          {
            "addr": "142b6f458",
            "instruction": "pop rsi"
          },
          {
            "addr": "142b6f459",
            "instruction": "pop r12"
          },
          {
            "addr": "142b6f45b",
            "instruction": "pop r13"
          },
          {
            "addr": "142b6f45d",
            "instruction": "pop r14"
          },
          {
            "addr": "142b6f45f",
            "instruction": "pop r15"
          },
          {
            "addr": "142b6f461",
            "instruction": "pop rbp"
          },
          {
            "addr": "142b6f462",
            "instruction": "retn"
          },
          {
            "addr": "142b6f470",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_142B6F470"
          },
          {
            "addr": "142b6f475",
            "instruction": "push rbp"
          },
          {
            "addr": "142b6f476",
            "instruction": "push r15"
          },
          {
            "addr": "142b6f478",
            "instruction": "push r14"
          },
          {
            "addr": "142b6f47a",
            "instruction": "push r13"
          },
          {
            "addr": "142b6f47c",
            "instruction": "push r12"
          },
          {
            "addr": "142b6f47e",
            "instruction": "push rsi"
          },
          {
            "addr": "142b6f47f",
            "instruction": "push rdi"
          },
          {
            "addr": "142b6f480",
            "instruction": "push rbx"
          },
          {
            "addr": "142b6f481",
            "instruction": "sub rsp, 68h"
          },
          {
            "addr": "142b6f485",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "142b6f48c",
            "instruction": "movaps [rsp+0A0h+var_50], xmm6"
          },
          {
            "addr": "142b6f491",
            "instruction": "lea rcx, [rbp+510h+var_F0]"
          },
          {
            "addr": "142b6f498",
            "instruction": "call sub_1408BBFE0",
            "refs": [
              {
                "addr": "0x1408bbfe0",
                "name": "sub_1408BBFE0"
              }
            ]
          },
          {
            "addr": "142b6f49d",
            "instruction": "movaps xmm6, [rsp+0A0h+var_50]"
          },
          {
            "addr": "142b6f4a2",
            "instruction": "add rsp, 68h"
          },
          {
            "addr": "142b6f4a6",
            "instruction": "pop rbx"
          },
          {
            "addr": "142b6f4a7",
            "instruction": "pop rdi"
          },
          {
            "addr": "142b6f4a8",
            "instruction": "pop rsi"
          },
          {
            "addr": "142b6f4a9",
            "instruction": "pop r12"
          },
          {
            "addr": "142b6f4ab",
            "instruction": "pop r13"
          },
          {
            "addr": "142b6f4ad",
            "instruction": "pop r14"
          },
          {
            "addr": "142b6f4af",
            "instruction": "pop r15"
          },
          {
            "addr": "142b6f4b1",
            "instruction": "pop rbp"
          },
          {
            "addr": "142b6f4b2",
            "instruction": "retn"
          },
          {
            "addr": "142b6f4c0",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_142B6F4C0"
          },
          {
            "addr": "142b6f4c5",
            "instruction": "push rbp"
          },
          {
            "addr": "142b6f4c6",
            "instruction": "push r15"
          },
          {
            "addr": "142b6f4c8",
            "instruction": "push r14"
          },
          {
            "addr": "142b6f4ca",
            "instruction": "push r13"
          },
          {
            "addr": "142b6f4cc",
            "instruction": "push r12"
          },
          {
            "addr": "142b6f4ce",
            "instruction": "push rsi"
          },
          {
            "addr": "142b6f4cf",
            "instruction": "push rdi"
          },
          {
            "addr": "142b6f4d0",
            "instruction": "push rbx"
          },
          {
            "addr": "142b6f4d1",
            "instruction": "sub rsp, 68h"
          },
          {
            "addr": "142b6f4d5",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "142b6f4dc",
            "instruction": "movaps [rsp+0A0h+var_50], xmm6"
          },
          {
            "addr": "142b6f4e1",
            "instruction": "call __std_terminate",
            "refs": [
              {
                "addr": "0x1500cbed0",
                "name": "__std_terminate"
              }
            ]
          },
          {
            "addr": "142b6f4e6",
            "instruction": "int 3; Trap to Debugger",
            "comments": [
              "Trap to Debugger"
            ]
          },
          {
            "addr": "142b6f4f0",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_142B6F4F0"
          },
          {
            "addr": "142b6f4f5",
            "instruction": "push rbp"
          },
          {
            "addr": "142b6f4f6",
            "instruction": "push r15"
          },
          {
            "addr": "142b6f4f8",
            "instruction": "push r14"
          },
          {
            "addr": "142b6f4fa",
            "instruction": "push r13"
          },
          {
            "addr": "142b6f4fc",
            "instruction": "push r12"
          },
          {
            "addr": "142b6f4fe",
            "instruction": "push rsi"
          },
          {
            "addr": "142b6f4ff",
            "instruction": "push rdi"
          },
          {
            "addr": "142b6f500",
            "instruction": "push rbx"
          },
          {
            "addr": "142b6f501",
            "instruction": "sub rsp, 68h"
          },
          {
            "addr": "142b6f505",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "142b6f50c",
            "instruction": "movaps [rsp+0A0h+var_50], xmm6"
          },
          {
            "addr": "142b6f511",
            "instruction": "lea rcx, [rbp+510h+var_150]"
          },
          {
            "addr": "142b6f518",
            "instruction": "call sub_1408BBFE0",
            "refs": [
              {
                "addr": "0x1408bbfe0",
                "name": "sub_1408BBFE0"
              }
            ]
          },
          {
            "addr": "142b6f51d",
            "instruction": "movaps xmm6, [rsp+0A0h+var_50]"
          },
          {
            "addr": "142b6f522",
            "instruction": "add rsp, 68h"
          },
          {
            "addr": "142b6f526",
            "instruction": "pop rbx"
          },
          {
            "addr": "142b6f527",
            "instruction": "pop rdi"
          },
          {
            "addr": "142b6f528",
            "instruction": "pop rsi"
          },
          {
            "addr": "142b6f529",
            "instruction": "pop r12"
          },
          {
            "addr": "142b6f52b",
            "instruction": "pop r13"
          },
          {
            "addr": "142b6f52d",
            "instruction": "pop r14"
          },
          {
            "addr": "142b6f52f",
            "instruction": "pop r15"
          },
          {
            "addr": "142b6f531",
            "instruction": "pop rbp"
          },
          {
            "addr": "142b6f532",
            "instruction": "retn"
          },
          {
            "addr": "142b6f540",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_142B6F540"
          },
          {
            "addr": "142b6f545",
            "instruction": "push rbp"
          },
          {
            "addr": "142b6f546",
            "instruction": "push r15"
          },
          {
            "addr": "142b6f548",
            "instruction": "push r14"
          },
          {
            "addr": "142b6f54a",
            "instruction": "push r13"
          },
          {
            "addr": "142b6f54c",
            "instruction": "push r12"
          },
          {
            "addr": "142b6f54e",
            "instruction": "push rsi"
          },
          {
            "addr": "142b6f54f",
            "instruction": "push rdi"
          },
          {
            "addr": "142b6f550",
            "instruction": "push rbx"
          },
          {
            "addr": "142b6f551",
            "instruction": "sub rsp, 68h"
          },
          {
            "addr": "142b6f555",
            "instruction": "lea rbp, [rdx+80h]"
          }
        ],
        "stack_frame": [
          {
            "name": "var_5E8",
            "offset": "0x150",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_580",
            "offset": "0x1b8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "Reserved",
            "offset": "0x1c8",
            "size": "0x8",
            "type": "uintptr_t"
          },
          {
            "name": "var_568",
            "offset": "0x1d0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_560",
            "offset": "0x1d8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_558",
            "offset": "0x1e0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_550",
            "offset": "0x1e8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_548",
            "offset": "0x1f0",
            "size": "0x4",
            "type": "_DWORD"
          },
          {
            "name": "var_540",
            "offset": "0x1f8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_538",
            "offset": "0x200",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_530",
            "offset": "0x208",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_528",
            "offset": "0x210",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_516",
            "offset": "0x222",
            "size": "0x2",
            "type": "_WORD"
          },
          {
            "name": "var_514",
            "offset": "0x224",
            "size": "0x4",
            "type": "_DWORD"
          },
          {
            "name": "var_510",
            "offset": "0x228",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_498",
            "offset": "0x2a0",
            "size": "0x4",
            "type": "_DWORD"
          },
          {
            "name": "var_490",
            "offset": "0x2a8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_488",
            "offset": "0x2b0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_480",
            "offset": "0x2b8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_470",
            "offset": "0x2c8",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_468",
            "offset": "0x2d0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_460",
            "offset": "0x2d8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_458",
            "offset": "0x2e0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_450",
            "offset": "0x2e8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_448",
            "offset": "0x2f0",
            "size": "0x4",
            "type": "_DWORD"
          },
          {
            "name": "var_440",
            "offset": "0x2f8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_438",
            "offset": "0x300",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_430",
            "offset": "0x308",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_428",
            "offset": "0x310",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_420",
            "offset": "0x318",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_418",
            "offset": "0x320",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_410",
            "offset": "0x328",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_400",
            "offset": "0x338",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_3F0",
            "offset": "0x348",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_3E0",
            "offset": "0x358",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_3D0",
            "offset": "0x368",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_3C8",
            "offset": "0x370",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_3C0",
            "offset": "0x378",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_3B8",
            "offset": "0x380",
            "size": "0x18",
            "type": "char[24]"
          },
          {
            "name": "var_3A0",
            "offset": "0x398",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_398",
            "offset": "0x3a0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_390",
            "offset": "0x3a8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_388",
            "offset": "0x3b0",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_380",
            "offset": "0x3b8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_378",
            "offset": "0x3c0",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_368",
            "offset": "0x3d0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_360",
            "offset": "0x3d8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_358",
            "offset": "0x3e0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_350",
            "offset": "0x3e8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_348",
            "offset": "0x3f0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_340",
            "offset": "0x3f8",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_338",
            "offset": "0x400",
            "size": "0x8",
            "type": "char[8]"
          },
          {
            "name": "var_330",
            "offset": "0x408",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_320",
            "offset": "0x418",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_318",
            "offset": "0x420",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_310",
            "offset": "0x428",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_308",
            "offset": "0x430",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_300",
            "offset": "0x438",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2F8",
            "offset": "0x440",
            "size": "0x8",
            "type": "_Mtx_t"
          },
          {
            "name": "var_2F0",
            "offset": "0x448",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_2E0",
            "offset": "0x458",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_2C8",
            "offset": "0x470",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2C0",
            "offset": "0x478",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_2B0",
            "offset": "0x488",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_2A8",
            "offset": "0x490",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2A0",
            "offset": "0x498",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_298",
            "offset": "0x4a0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_290",
            "offset": "0x4a8",
            "size": "0x10",
            "type": "void *[2]"
          },
          {
            "name": "var_280",
            "offset": "0x4b8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_270",
            "offset": "0x4c8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_260",
            "offset": "0x4d8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_250",
            "offset": "0x4e8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_240",
            "offset": "0x4f8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_230",
            "offset": "0x508",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "SRWLock",
            "offset": "0x518",
            "size": "0x10",
            "type": "PSRWLOCK[2]"
          },
          {
            "name": "var_210",
            "offset": "0x528",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_200",
            "offset": "0x538",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_1F0",
            "offset": "0x548",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_1E0",
            "offset": "0x558",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_1D0",
            "offset": "0x568",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_170",
            "offset": "0x5c8",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_168",
            "offset": "0x5d0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_160",
            "offset": "0x5d8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_150",
            "offset": "0x5e8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_140",
            "offset": "0x5f8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_128",
            "offset": "0x610",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_120",
            "offset": "0x618",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_110",
            "offset": "0x628",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_108",
            "offset": "0x630",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_100",
            "offset": "0x638",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_F8",
            "offset": "0x640",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_F0",
            "offset": "0x648",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_E0",
            "offset": "0x658",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_D0",
            "offset": "0x668",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_C0",
            "offset": "0x678",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_B0",
            "offset": "0x688",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_9C",
            "offset": "0x69c",
            "size": "0x4",
            "type": "_DWORD"
          },
          {
            "name": "var_98",
            "offset": "0x6a0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_90",
            "offset": "0x6a8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_84",
            "offset": "0x6b4",
            "size": "0x4",
            "type": "_DWORD"
          },
          {
            "name": "var_80",
            "offset": "0x6b8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_72",
            "offset": "0x6c6",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_71",
            "offset": "0x6c7",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "Src",
            "offset": "0x6c8",
            "size": "0x8",
            "type": "void *"
          },
          {
            "name": "var_61",
            "offset": "0x6d7",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_60",
            "offset": "0x6d8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_50",
            "offset": "0x6e8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "__saved_registers",
            "offset": "0x738",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "__return_address",
            "offset": "0x740",
            "size": "0x8",
            "type": "_UNKNOWN *"
          },
          {
            "name": "arg_8",
            "offset": "0x750",
            "size": "0x8",
            "type": "_QWORD"
          }
        ],
        "return_type": "int",
        "arguments": [
          {
            "name": "arg0",
            "type": "__int64 *"
          },
          {
            "name": "arg1",
            "type": "__m128i *"
          }
        ]
      },
      "instruction_count": 300,
      "total_instructions": null,
      "cursor": {
        "next": 2400
      }
    },
    {
      "addr": "0x142B6C910",
      "asm": {
        "name": "sub_142B6C910",
        "start_ea": "0x142b6c910",
        "segment": ".text",
        "lines": [
          {
            "addr": "142b6f55c",
            "instruction": "movaps [rsp+0A0h+var_50], xmm6"
          },
          {
            "addr": "142b6f561",
            "instruction": "lea rcx, [rbp+510h+var_F0]"
          },
          {
            "addr": "142b6f568",
            "instruction": "call sub_1408AA4F0",
            "refs": [
              {
                "addr": "0x1408aa4f0",
                "name": "sub_1408AA4F0"
              }
            ]
          },
          {
            "addr": "142b6f56d",
            "instruction": "movaps xmm6, [rsp+0A0h+var_50]"
          },
          {
            "addr": "142b6f572",
            "instruction": "add rsp, 68h"
          },
          {
            "addr": "142b6f576",
            "instruction": "pop rbx"
          },
          {
            "addr": "142b6f577",
            "instruction": "pop rdi"
          },
          {
            "addr": "142b6f578",
            "instruction": "pop rsi"
          },
          {
            "addr": "142b6f579",
            "instruction": "pop r12"
          },
          {
            "addr": "142b6f57b",
            "instruction": "pop r13"
          },
          {
            "addr": "142b6f57d",
            "instruction": "pop r14"
          },
          {
            "addr": "142b6f57f",
            "instruction": "pop r15"
          },
          {
            "addr": "142b6f581",
            "instruction": "pop rbp"
          },
          {
            "addr": "142b6f582",
            "instruction": "retn"
          },
          {
            "addr": "142b6f590",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_142B6F590"
          },
          {
            "addr": "142b6f595",
            "instruction": "push rbp"
          },
          {
            "addr": "142b6f596",
            "instruction": "push r15"
          },
          {
            "addr": "142b6f598",
            "instruction": "push r14"
          },
          {
            "addr": "142b6f59a",
            "instruction": "push r13"
          },
          {
            "addr": "142b6f59c",
            "instruction": "push r12"
          },
          {
            "addr": "142b6f59e",
            "instruction": "push rsi"
          },
          {
            "addr": "142b6f59f",
            "instruction": "push rdi"
          },
          {
            "addr": "142b6f5a0",
            "instruction": "push rbx"
          },
          {
            "addr": "142b6f5a1",
            "instruction": "sub rsp, 68h"
          },
          {
            "addr": "142b6f5a5",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "142b6f5ac",
            "instruction": "movaps [rsp+0A0h+var_50], xmm6"
          },
          {
            "addr": "142b6f5b1",
            "instruction": "lea rcx, [rbp+510h+SRWLock]"
          },
          {
            "addr": "142b6f5b8",
            "instruction": "call sub_1408E73B0",
            "refs": [
              {
                "addr": "0x1408e73b0",
                "name": "sub_1408E73B0"
              }
            ]
          },
          {
            "addr": "142b6f5bd",
            "instruction": "movaps xmm6, [rsp+0A0h+var_50]"
          },
          {
            "addr": "142b6f5c2",
            "instruction": "add rsp, 68h"
          },
          {
            "addr": "142b6f5c6",
            "instruction": "pop rbx"
          },
          {
            "addr": "142b6f5c7",
            "instruction": "pop rdi"
          },
          {
            "addr": "142b6f5c8",
            "instruction": "pop rsi"
          },
          {
            "addr": "142b6f5c9",
            "instruction": "pop r12"
          },
          {
            "addr": "142b6f5cb",
            "instruction": "pop r13"
          },
          {
            "addr": "142b6f5cd",
            "instruction": "pop r14"
          },
          {
            "addr": "142b6f5cf",
            "instruction": "pop r15"
          },
          {
            "addr": "142b6f5d1",
            "instruction": "pop rbp"
          },
          {
            "addr": "142b6f5d2",
            "instruction": "retn"
          },
          {
            "addr": "142b6f5e0",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_142B6F5E0"
          },
          {
            "addr": "142b6f5e5",
            "instruction": "push rbp"
          },
          {
            "addr": "142b6f5e6",
            "instruction": "push r15"
          },
          {
            "addr": "142b6f5e8",
            "instruction": "push r14"
          },
          {
            "addr": "142b6f5ea",
            "instruction": "push r13"
          },
          {
            "addr": "142b6f5ec",
            "instruction": "push r12"
          },
          {
            "addr": "142b6f5ee",
            "instruction": "push rsi"
          },
          {
            "addr": "142b6f5ef",
            "instruction": "push rdi"
          },
          {
            "addr": "142b6f5f0",
            "instruction": "push rbx"
          },
          {
            "addr": "142b6f5f1",
            "instruction": "sub rsp, 68h"
          },
          {
            "addr": "142b6f5f5",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "142b6f5fc",
            "instruction": "movaps [rsp+0A0h+var_50], xmm6"
          },
          {
            "addr": "142b6f601",
            "instruction": "lea rcx, [rbp+510h+var_2F0]"
          },
          {
            "addr": "142b6f608",
            "instruction": "call sub_140CE7770",
            "refs": [
              {
                "addr": "0x140ce7770",
                "name": "sub_140CE7770"
              }
            ]
          },
          {
            "addr": "142b6f60d",
            "instruction": "movaps xmm6, [rsp+0A0h+var_50]"
          },
          {
            "addr": "142b6f612",
            "instruction": "add rsp, 68h"
          },
          {
            "addr": "142b6f616",
            "instruction": "pop rbx"
          },
          {
            "addr": "142b6f617",
            "instruction": "pop rdi"
          },
          {
            "addr": "142b6f618",
            "instruction": "pop rsi"
          },
          {
            "addr": "142b6f619",
            "instruction": "pop r12"
          },
          {
            "addr": "142b6f61b",
            "instruction": "pop r13"
          },
          {
            "addr": "142b6f61d",
            "instruction": "pop r14"
          },
          {
            "addr": "142b6f61f",
            "instruction": "pop r15"
          },
          {
            "addr": "142b6f621",
            "instruction": "pop rbp"
          },
          {
            "addr": "142b6f622",
            "instruction": "retn"
          },
          {
            "addr": "142b6f630",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_142B6F630"
          },
          {
            "addr": "142b6f635",
            "instruction": "push rbp"
          },
          {
            "addr": "142b6f636",
            "instruction": "push r15"
          },
          {
            "addr": "142b6f638",
            "instruction": "push r14"
          },
          {
            "addr": "142b6f63a",
            "instruction": "push r13"
          },
          {
            "addr": "142b6f63c",
            "instruction": "push r12"
          },
          {
            "addr": "142b6f63e",
            "instruction": "push rsi"
          },
          {
            "addr": "142b6f63f",
            "instruction": "push rdi"
          },
          {
            "addr": "142b6f640",
            "instruction": "push rbx"
          },
          {
            "addr": "142b6f641",
            "instruction": "sub rsp, 68h"
          },
          {
            "addr": "142b6f645",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "142b6f64c",
            "instruction": "movaps [rsp+0A0h+var_50], xmm6"
          },
          {
            "addr": "142b6f651",
            "instruction": "lea rcx, [rbp+510h+var_100]"
          },
          {
            "addr": "142b6f658",
            "instruction": "call sub_1408AF1B0",
            "refs": [
              {
                "addr": "0x1408af1b0",
                "name": "sub_1408AF1B0"
              }
            ]
          },
          {
            "addr": "142b6f65d",
            "instruction": "movaps xmm6, [rsp+0A0h+var_50]"
          },
          {
            "addr": "142b6f662",
            "instruction": "add rsp, 68h"
          },
          {
            "addr": "142b6f666",
            "instruction": "pop rbx"
          },
          {
            "addr": "142b6f667",
            "instruction": "pop rdi"
          },
          {
            "addr": "142b6f668",
            "instruction": "pop rsi"
          },
          {
            "addr": "142b6f669",
            "instruction": "pop r12"
          },
          {
            "addr": "142b6f66b",
            "instruction": "pop r13"
          },
          {
            "addr": "142b6f66d",
            "instruction": "pop r14"
          },
          {
            "addr": "142b6f66f",
            "instruction": "pop r15"
          },
          {
            "addr": "142b6f671",
            "instruction": "pop rbp"
          },
          {
            "addr": "142b6f672",
            "instruction": "retn"
          },
          {
            "addr": "142b6f680",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_142B6F680"
          },
          {
            "addr": "142b6f685",
            "instruction": "push rbp"
          },
          {
            "addr": "142b6f686",
            "instruction": "push r15"
          },
          {
            "addr": "142b6f688",
            "instruction": "push r14"
          },
          {
            "addr": "142b6f68a",
            "instruction": "push r13"
          },
          {
            "addr": "142b6f68c",
            "instruction": "push r12"
          },
          {
            "addr": "142b6f68e",
            "instruction": "push rsi"
          },
          {
            "addr": "142b6f68f",
            "instruction": "push rdi"
          },
          {
            "addr": "142b6f690",
            "instruction": "push rbx"
          },
          {
            "addr": "142b6f691",
            "instruction": "sub rsp, 68h"
          },
          {
            "addr": "142b6f695",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "142b6f69c",
            "instruction": "movaps [rsp+0A0h+var_50], xmm6"
          },
          {
            "addr": "142b6f6a1",
            "instruction": "lea rcx, [rbp+510h+var_380]"
          },
          {
            "addr": "142b6f6a8",
            "instruction": "call sub_140C42B60",
            "refs": [
              {
                "addr": "0x140c42b60",
                "name": "sub_140C42B60"
              }
            ]
          },
          {
            "addr": "142b6f6ad",
            "instruction": "movaps xmm6, [rsp+0A0h+var_50]"
          },
          {
            "addr": "142b6f6b2",
            "instruction": "add rsp, 68h"
          },
          {
            "addr": "142b6f6b6",
            "instruction": "pop rbx"
          },
          {
            "addr": "142b6f6b7",
            "instruction": "pop rdi"
          },
          {
            "addr": "142b6f6b8",
            "instruction": "pop rsi"
          },
          {
            "addr": "142b6f6b9",
            "instruction": "pop r12"
          },
          {
            "addr": "142b6f6bb",
            "instruction": "pop r13"
          },
          {
            "addr": "142b6f6bd",
            "instruction": "pop r14"
          },
          {
            "addr": "142b6f6bf",
            "instruction": "pop r15"
          },
          {
            "addr": "142b6f6c1",
            "instruction": "pop rbp"
          },
          {
            "addr": "142b6f6c2",
            "instruction": "retn"
          },
          {
            "addr": "142b6f6d0",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_142B6F6D0"
          },
          {
            "addr": "142b6f6d5",
            "instruction": "push rbp"
          },
          {
            "addr": "142b6f6d6",
            "instruction": "push r15"
          },
          {
            "addr": "142b6f6d8",
            "instruction": "push r14"
          },
          {
            "addr": "142b6f6da",
            "instruction": "push r13"
          },
          {
            "addr": "142b6f6dc",
            "instruction": "push r12"
          },
          {
            "addr": "142b6f6de",
            "instruction": "push rsi"
          },
          {
            "addr": "142b6f6df",
            "instruction": "push rdi"
          },
          {
            "addr": "142b6f6e0",
            "instruction": "push rbx"
          },
          {
            "addr": "142b6f6e1",
            "instruction": "sub rsp, 68h"
          },
          {
            "addr": "142b6f6e5",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "142b6f6ec",
            "instruction": "movaps [rsp+0A0h+var_50], xmm6"
          },
          {
            "addr": "142b6f6f1",
            "instruction": "lea rcx, [rbp+510h+var_F0]"
          },
          {
            "addr": "142b6f6f8",
            "instruction": "call sub_14002AF30",
            "refs": [
              {
                "addr": "0x14002af30",
                "name": "sub_14002AF30"
              }
            ]
          },
          {
            "addr": "142b6f6fd",
            "instruction": "movaps xmm6, [rsp+0A0h+var_50]"
          },
          {
            "addr": "142b6f702",
            "instruction": "add rsp, 68h"
          },
          {
            "addr": "142b6f706",
            "instruction": "pop rbx"
          },
          {
            "addr": "142b6f707",
            "instruction": "pop rdi"
          },
          {
            "addr": "142b6f708",
            "instruction": "pop rsi"
          },
          {
            "addr": "142b6f709",
            "instruction": "pop r12"
          },
          {
            "addr": "142b6f70b",
            "instruction": "pop r13"
          },
          {
            "addr": "142b6f70d",
            "instruction": "pop r14"
          },
          {
            "addr": "142b6f70f",
            "instruction": "pop r15"
          },
          {
            "addr": "142b6f711",
            "instruction": "pop rbp"
          },
          {
            "addr": "142b6f712",
            "instruction": "retn"
          },
          {
            "addr": "142b6f720",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_142B6F720"
          },
          {
            "addr": "142b6f725",
            "instruction": "push rbp"
          },
          {
            "addr": "142b6f726",
            "instruction": "push r15"
          },
          {
            "addr": "142b6f728",
            "instruction": "push r14"
          },
          {
            "addr": "142b6f72a",
            "instruction": "push r13"
          },
          {
            "addr": "142b6f72c",
            "instruction": "push r12"
          },
          {
            "addr": "142b6f72e",
            "instruction": "push rsi"
          },
          {
            "addr": "142b6f72f",
            "instruction": "push rdi"
          },
          {
            "addr": "142b6f730",
            "instruction": "push rbx"
          },
          {
            "addr": "142b6f731",
            "instruction": "sub rsp, 68h"
          },
          {
            "addr": "142b6f735",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "142b6f73c",
            "instruction": "movaps [rsp+0A0h+var_50], xmm6"
          },
          {
            "addr": "142b6f741",
            "instruction": "lea rcx, [rbp+510h+SRWLock]"
          },
          {
            "addr": "142b6f748",
            "instruction": "call sub_140C42B60",
            "refs": [
              {
                "addr": "0x140c42b60",
                "name": "sub_140C42B60"
              }
            ]
          },
          {
            "addr": "142b6f74d",
            "instruction": "movaps xmm6, [rsp+0A0h+var_50]"
          },
          {
            "addr": "142b6f752",
            "instruction": "add rsp, 68h"
          },
          {
            "addr": "142b6f756",
            "instruction": "pop rbx"
          },
          {
            "addr": "142b6f757",
            "instruction": "pop rdi"
          },
          {
            "addr": "142b6f758",
            "instruction": "pop rsi"
          },
          {
            "addr": "142b6f759",
            "instruction": "pop r12"
          },
          {
            "addr": "142b6f75b",
            "instruction": "pop r13"
          },
          {
            "addr": "142b6f75d",
            "instruction": "pop r14"
          },
          {
            "addr": "142b6f75f",
            "instruction": "pop r15"
          },
          {
            "addr": "142b6f761",
            "instruction": "pop rbp"
          },
          {
            "addr": "142b6f762",
            "instruction": "retn"
          },
          {
            "addr": "142b6f770",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_142B6F770"
          },
          {
            "addr": "142b6f775",
            "instruction": "push rbp"
          },
          {
            "addr": "142b6f776",
            "instruction": "push r15"
          },
          {
            "addr": "142b6f778",
            "instruction": "push r14"
          },
          {
            "addr": "142b6f77a",
            "instruction": "push r13"
          },
          {
            "addr": "142b6f77c",
            "instruction": "push r12"
          },
          {
            "addr": "142b6f77e",
            "instruction": "push rsi"
          },
          {
            "addr": "142b6f77f",
            "instruction": "push rdi"
          },
          {
            "addr": "142b6f780",
            "instruction": "push rbx"
          },
          {
            "addr": "142b6f781",
            "instruction": "sub rsp, 68h"
          },
          {
            "addr": "142b6f785",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "142b6f78c",
            "instruction": "movaps [rsp+0A0h+var_50], xmm6"
          },
          {
            "addr": "142b6f791",
            "instruction": "lea rcx, [rbp+510h+var_2A8]"
          },
          {
            "addr": "142b6f798",
            "instruction": "call sub_1408AF1B0",
            "refs": [
              {
                "addr": "0x1408af1b0",
                "name": "sub_1408AF1B0"
              }
            ]
          },
          {
            "addr": "142b6f79d",
            "instruction": "movaps xmm6, [rsp+0A0h+var_50]"
          },
          {
            "addr": "142b6f7a2",
            "instruction": "add rsp, 68h"
          },
          {
            "addr": "142b6f7a6",
            "instruction": "pop rbx"
          },
          {
            "addr": "142b6f7a7",
            "instruction": "pop rdi"
          },
          {
            "addr": "142b6f7a8",
            "instruction": "pop rsi"
          },
          {
            "addr": "142b6f7a9",
            "instruction": "pop r12"
          },
          {
            "addr": "142b6f7ab",
            "instruction": "pop r13"
          },
          {
            "addr": "142b6f7ad",
            "instruction": "pop r14"
          },
          {
            "addr": "142b6f7af",
            "instruction": "pop r15"
          },
          {
            "addr": "142b6f7b1",
            "instruction": "pop rbp"
          },
          {
            "addr": "142b6f7b2",
            "instruction": "retn"
          },
          {
            "addr": "142b6f7c0",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_142B6F7C0"
          },
          {
            "addr": "142b6f7c5",
            "instruction": "push rbp"
          },
          {
            "addr": "142b6f7c6",
            "instruction": "push r15"
          },
          {
            "addr": "142b6f7c8",
            "instruction": "push r14"
          },
          {
            "addr": "142b6f7ca",
            "instruction": "push r13"
          },
          {
            "addr": "142b6f7cc",
            "instruction": "push r12"
          },
          {
            "addr": "142b6f7ce",
            "instruction": "push rsi"
          },
          {
            "addr": "142b6f7cf",
            "instruction": "push rdi"
          },
          {
            "addr": "142b6f7d0",
            "instruction": "push rbx"
          },
          {
            "addr": "142b6f7d1",
            "instruction": "sub rsp, 68h"
          },
          {
            "addr": "142b6f7d5",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "142b6f7dc",
            "instruction": "movaps [rsp+0A0h+var_50], xmm6"
          },
          {
            "addr": "142b6f7e1",
            "instruction": "lea rcx, [rbp+510h+var_160]"
          },
          {
            "addr": "142b6f7e8",
            "instruction": "call sub_1408AF1B0",
            "refs": [
              {
                "addr": "0x1408af1b0",
                "name": "sub_1408AF1B0"
              }
            ]
          },
          {
            "addr": "142b6f7ed",
            "instruction": "mov rcx, cs:off_1538E3C00",
            "refs": [
              {
                "addr": "0x1538e3c00",
                "name": "off_1538E3C00"
              }
            ]
          },
          {
            "addr": "142b6f7f4",
            "instruction": "mov rax, [rcx]"
          },
          {
            "addr": "142b6f7f7",
            "instruction": "mov rax, [rax+10h]"
          },
          {
            "addr": "142b6f7fb",
            "instruction": "movzx edx, [rbp+510h+var_71]"
          },
          {
            "addr": "142b6f802",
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
            "addr": "142b6f808",
            "instruction": "movaps xmm6, [rsp+0A0h+var_50]"
          },
          {
            "addr": "142b6f80d",
            "instruction": "add rsp, 68h"
          },
          {
            "addr": "142b6f811",
            "instruction": "pop rbx"
          },
          {
            "addr": "142b6f812",
            "instruction": "pop rdi"
          },
          {
            "addr": "142b6f813",
            "instruction": "pop rsi"
          },
          {
            "addr": "142b6f814",
            "instruction": "pop r12"
          },
          {
            "addr": "142b6f816",
            "instruction": "pop r13"
          },
          {
            "addr": "142b6f818",
            "instruction": "pop r14"
          },
          {
            "addr": "142b6f81a",
            "instruction": "pop r15"
          },
          {
            "addr": "142b6f81c",
            "instruction": "pop rbp"
          },
          {
            "addr": "142b6f81d",
            "instruction": "retn"
          },
          {
            "addr": "142b6f820",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_142B6F820"
          },
          {
            "addr": "142b6f825",
            "instruction": "push rbp"
          },
          {
            "addr": "142b6f826",
            "instruction": "push r15"
          },
          {
            "addr": "142b6f828",
            "instruction": "push r14"
          },
          {
            "addr": "142b6f82a",
            "instruction": "push r13"
          },
          {
            "addr": "142b6f82c",
            "instruction": "push r12"
          },
          {
            "addr": "142b6f82e",
            "instruction": "push rsi"
          },
          {
            "addr": "142b6f82f",
            "instruction": "push rdi"
          },
          {
            "addr": "142b6f830",
            "instruction": "push rbx"
          },
          {
            "addr": "142b6f831",
            "instruction": "sub rsp, 68h"
          },
          {
            "addr": "142b6f835",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "142b6f83c",
            "instruction": "movaps [rsp+0A0h+var_50], xmm6"
          },
          {
            "addr": "142b6f841",
            "instruction": "lea rcx, [rbp+510h+var_490]"
          },
          {
            "addr": "142b6f848",
            "instruction": "call sub_141941620",
            "refs": [
              {
                "addr": "0x141941620",
                "name": "sub_141941620"
              }
            ]
          },
          {
            "addr": "142b6f84d",
            "instruction": "movaps xmm6, [rsp+0A0h+var_50]"
          },
          {
            "addr": "142b6f852",
            "instruction": "add rsp, 68h"
          },
          {
            "addr": "142b6f856",
            "instruction": "pop rbx"
          },
          {
            "addr": "142b6f857",
            "instruction": "pop rdi"
          },
          {
            "addr": "142b6f858",
            "instruction": "pop rsi"
          },
          {
            "addr": "142b6f859",
            "instruction": "pop r12"
          },
          {
            "addr": "142b6f85b",
            "instruction": "pop r13"
          },
          {
            "addr": "142b6f85d",
            "instruction": "pop r14"
          },
          {
            "addr": "142b6f85f",
            "instruction": "pop r15"
          },
          {
            "addr": "142b6f861",
            "instruction": "pop rbp"
          },
          {
            "addr": "142b6f862",
            "instruction": "retn"
          },
          {
            "addr": "142b6f870",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_142B6F870"
          },
          {
            "addr": "142b6f875",
            "instruction": "push rbp"
          },
          {
            "addr": "142b6f876",
            "instruction": "push r15"
          },
          {
            "addr": "142b6f878",
            "instruction": "push r14"
          },
          {
            "addr": "142b6f87a",
            "instruction": "push r13"
          },
          {
            "addr": "142b6f87c",
            "instruction": "push r12"
          },
          {
            "addr": "142b6f87e",
            "instruction": "push rsi"
          },
          {
            "addr": "142b6f87f",
            "instruction": "push rdi"
          },
          {
            "addr": "142b6f880",
            "instruction": "push rbx"
          },
          {
            "addr": "142b6f881",
            "instruction": "sub rsp, 68h"
          },
          {
            "addr": "142b6f885",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "142b6f88c",
            "instruction": "movaps [rsp+0A0h+var_50], xmm6"
          },
          {
            "addr": "142b6f891",
            "instruction": "lea rcx, [rbp+510h+var_290]"
          },
          {
            "addr": "142b6f898",
            "instruction": "call sub_140079400",
            "refs": [
              {
                "addr": "0x140079400",
                "name": "sub_140079400"
              }
            ]
          },
          {
            "addr": "142b6f89d",
            "instruction": "movaps xmm6, [rsp+0A0h+var_50]"
          },
          {
            "addr": "142b6f8a2",
            "instruction": "add rsp, 68h"
          },
          {
            "addr": "142b6f8a6",
            "instruction": "pop rbx"
          },
          {
            "addr": "142b6f8a7",
            "instruction": "pop rdi"
          },
          {
            "addr": "142b6f8a8",
            "instruction": "pop rsi"
          },
          {
            "addr": "142b6f8a9",
            "instruction": "pop r12"
          },
          {
            "addr": "142b6f8ab",
            "instruction": "pop r13"
          },
          {
            "addr": "142b6f8ad",
            "instruction": "pop r14"
          },
          {
            "addr": "142b6f8af",
            "instruction": "pop r15"
          },
          {
            "addr": "142b6f8b1",
            "instruction": "pop rbp"
          },
          {
            "addr": "142b6f8b2",
            "instruction": "retn"
          },
          {
            "addr": "142b6f8c0",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_142B6F8C0"
          },
          {
            "addr": "142b6f8c5",
            "instruction": "push rbp"
          },
          {
            "addr": "142b6f8c6",
            "instruction": "push r15"
          },
          {
            "addr": "142b6f8c8",
            "instruction": "push r14"
          },
          {
            "addr": "142b6f8ca",
            "instruction": "push r13"
          },
          {
            "addr": "142b6f8cc",
            "instruction": "push r12"
          },
          {
            "addr": "142b6f8ce",
            "instruction": "push rsi"
          },
          {
            "addr": "142b6f8cf",
            "instruction": "push rdi"
          },
          {
            "addr": "142b6f8d0",
            "instruction": "push rbx"
          },
          {
            "addr": "142b6f8d1",
            "instruction": "sub rsp, 68h"
          },
          {
            "addr": "142b6f8d5",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "142b6f8dc",
            "instruction": "movaps [rsp+0A0h+var_50], xmm6"
          },
          {
            "addr": "142b6f8e1",
            "instruction": "lea rcx, [rbp+510h+var_338]"
          },
          {
            "addr": "142b6f8e8",
            "instruction": "call sub_1431B5950",
            "refs": [
              {
                "addr": "0x1431b5950",
                "name": "sub_1431B5950"
              }
            ]
          },
          {
            "addr": "142b6f8ed",
            "instruction": "mov rcx, [rbp+510h+var_2F8]; _Mtx_t",
            "comments": [
              "_Mtx_t"
            ]
          },
          {
            "addr": "142b6f8f4",
            "instruction": "call _Mtx_unlock",
            "refs": [
              {
                "addr": "0x1500caaa0",
                "name": "_Mtx_unlock"
              }
            ]
          },
          {
            "addr": "142b6f8f9",
            "instruction": "movaps xmm6, [rsp+0A0h+var_50]"
          },
          {
            "addr": "142b6f8fe",
            "instruction": "add rsp, 68h"
          },
          {
            "addr": "142b6f902",
            "instruction": "pop rbx"
          },
          {
            "addr": "142b6f903",
            "instruction": "pop rdi"
          },
          {
            "addr": "142b6f904",
            "instruction": "pop rsi"
          },
          {
            "addr": "142b6f905",
            "instruction": "pop r12"
          },
          {
            "addr": "142b6f907",
            "instruction": "pop r13"
          },
          {
            "addr": "142b6f909",
            "instruction": "pop r14"
          },
          {
            "addr": "142b6f90b",
            "instruction": "pop r15"
          },
          {
            "addr": "142b6f90d",
            "instruction": "pop rbp"
          },
          {
            "addr": "142b6f90e",
            "instruction": "retn"
          },
          {
            "addr": "142b6f910",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_142B6F910"
          },
          {
            "addr": "142b6f915",
            "instruction": "push rbp"
          },
          {
            "addr": "142b6f916",
            "instruction": "push r15"
          },
          {
            "addr": "142b6f918",
            "instruction": "push r14"
          }
        ],
        "stack_frame": [
          {
            "name": "var_5E8",
            "offset": "0x150",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_580",
            "offset": "0x1b8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "Reserved",
            "offset": "0x1c8",
            "size": "0x8",
            "type": "uintptr_t"
          },
          {
            "name": "var_568",
            "offset": "0x1d0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_560",
            "offset": "0x1d8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_558",
            "offset": "0x1e0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_550",
            "offset": "0x1e8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_548",
            "offset": "0x1f0",
            "size": "0x4",
            "type": "_DWORD"
          },
          {
            "name": "var_540",
            "offset": "0x1f8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_538",
            "offset": "0x200",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_530",
            "offset": "0x208",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_528",
            "offset": "0x210",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_516",
            "offset": "0x222",
            "size": "0x2",
            "type": "_WORD"
          },
          {
            "name": "var_514",
            "offset": "0x224",
            "size": "0x4",
            "type": "_DWORD"
          },
          {
            "name": "var_510",
            "offset": "0x228",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_498",
            "offset": "0x2a0",
            "size": "0x4",
            "type": "_DWORD"
          },
          {
            "name": "var_490",
            "offset": "0x2a8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_488",
            "offset": "0x2b0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_480",
            "offset": "0x2b8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_470",
            "offset": "0x2c8",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_468",
            "offset": "0x2d0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_460",
            "offset": "0x2d8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_458",
            "offset": "0x2e0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_450",
            "offset": "0x2e8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_448",
            "offset": "0x2f0",
            "size": "0x4",
            "type": "_DWORD"
          },
          {
            "name": "var_440",
            "offset": "0x2f8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_438",
            "offset": "0x300",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_430",
            "offset": "0x308",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_428",
            "offset": "0x310",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_420",
            "offset": "0x318",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_418",
            "offset": "0x320",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_410",
            "offset": "0x328",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_400",
            "offset": "0x338",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_3F0",
            "offset": "0x348",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_3E0",
            "offset": "0x358",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_3D0",
            "offset": "0x368",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_3C8",
            "offset": "0x370",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_3C0",
            "offset": "0x378",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_3B8",
            "offset": "0x380",
            "size": "0x18",
            "type": "char[24]"
          },
          {
            "name": "var_3A0",
            "offset": "0x398",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_398",
            "offset": "0x3a0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_390",
            "offset": "0x3a8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_388",
            "offset": "0x3b0",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_380",
            "offset": "0x3b8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_378",
            "offset": "0x3c0",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_368",
            "offset": "0x3d0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_360",
            "offset": "0x3d8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_358",
            "offset": "0x3e0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_350",
            "offset": "0x3e8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_348",
            "offset": "0x3f0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_340",
            "offset": "0x3f8",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_338",
            "offset": "0x400",
            "size": "0x8",
            "type": "char[8]"
          },
          {
            "name": "var_330",
            "offset": "0x408",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_320",
            "offset": "0x418",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_318",
            "offset": "0x420",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_310",
            "offset": "0x428",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_308",
            "offset": "0x430",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_300",
            "offset": "0x438",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2F8",
            "offset": "0x440",
            "size": "0x8",
            "type": "_Mtx_t"
          },
          {
            "name": "var_2F0",
            "offset": "0x448",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_2E0",
            "offset": "0x458",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_2C8",
            "offset": "0x470",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2C0",
            "offset": "0x478",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_2B0",
            "offset": "0x488",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_2A8",
            "offset": "0x490",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2A0",
            "offset": "0x498",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_298",
            "offset": "0x4a0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_290",
            "offset": "0x4a8",
            "size": "0x10",
            "type": "void *[2]"
          },
          {
            "name": "var_280",
            "offset": "0x4b8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_270",
            "offset": "0x4c8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_260",
            "offset": "0x4d8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_250",
            "offset": "0x4e8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_240",
            "offset": "0x4f8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_230",
            "offset": "0x508",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "SRWLock",
            "offset": "0x518",
            "size": "0x10",
            "type": "PSRWLOCK[2]"
          },
          {
            "name": "var_210",
            "offset": "0x528",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_200",
            "offset": "0x538",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_1F0",
            "offset": "0x548",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_1E0",
            "offset": "0x558",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_1D0",
            "offset": "0x568",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_170",
            "offset": "0x5c8",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_168",
            "offset": "0x5d0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_160",
            "offset": "0x5d8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_150",
            "offset": "0x5e8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_140",
            "offset": "0x5f8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_128",
            "offset": "0x610",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_120",
            "offset": "0x618",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_110",
            "offset": "0x628",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_108",
            "offset": "0x630",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_100",
            "offset": "0x638",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_F8",
            "offset": "0x640",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_F0",
            "offset": "0x648",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_E0",
            "offset": "0x658",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_D0",
            "offset": "0x668",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_C0",
            "offset": "0x678",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_B0",
            "offset": "0x688",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_9C",
            "offset": "0x69c",
            "size": "0x4",
            "type": "_DWORD"
          },
          {
            "name": "var_98",
            "offset": "0x6a0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_90",
            "offset": "0x6a8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_84",
            "offset": "0x6b4",
            "size": "0x4",
            "type": "_DWORD"
          },
          {
            "name": "var_80",
            "offset": "0x6b8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_72",
            "offset": "0x6c6",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_71",
            "offset": "0x6c7",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "Src",
            "offset": "0x6c8",
            "size": "0x8",
            "type": "void *"
          },
          {
            "name": "var_61",
            "offset": "0x6d7",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_60",
            "offset": "0x6d8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_50",
            "offset": "0x6e8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "__saved_registers",
            "offset": "0x738",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "__return_address",
            "offset": "0x740",
            "size": "0x8",
            "type": "_UNKNOWN *"
          },
          {
            "name": "arg_8",
            "offset": "0x750",
            "size": "0x8",
            "type": "_QWORD"
          }
        ],
        "return_type": "int",
        "arguments": [
          {
            "name": "arg0",
            "type": "__int64 *"
          },
          {
            "name": "arg1",
            "type": "__m128i *"
          }
        ]
      },
      "instruction_count": 300,
      "total_instructions": null,
      "cursor": {
        "next": 2700
      }
    },
    {
      "addr": "0x142B6C910",
      "asm": {
        "name": "sub_142B6C910",
        "start_ea": "0x142b6c910",
        "segment": ".text",
        "lines": [
          {
            "addr": "142b6f91a",
            "instruction": "push r13"
          },
          {
            "addr": "142b6f91c",
            "instruction": "push r12"
          },
          {
            "addr": "142b6f91e",
            "instruction": "push rsi"
          },
          {
            "addr": "142b6f91f",
            "instruction": "push rdi"
          },
          {
            "addr": "142b6f920",
            "instruction": "push rbx"
          },
          {
            "addr": "142b6f921",
            "instruction": "sub rsp, 68h"
          },
          {
            "addr": "142b6f925",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "142b6f92c",
            "instruction": "movaps [rsp+0A0h+var_50], xmm6"
          },
          {
            "addr": "142b6f931",
            "instruction": "call __std_terminate",
            "refs": [
              {
                "addr": "0x1500cbed0",
                "name": "__std_terminate"
              }
            ]
          },
          {
            "addr": "142b6f936",
            "instruction": "int 3; Trap to Debugger",
            "comments": [
              "Trap to Debugger"
            ]
          },
          {
            "addr": "142b6f940",
            "instruction": "mov [rsp+590h+var_580], rdx",
            "label": "loc_142B6F940"
          },
          {
            "addr": "142b6f945",
            "instruction": "push rbp"
          },
          {
            "addr": "142b6f946",
            "instruction": "push r15"
          },
          {
            "addr": "142b6f948",
            "instruction": "push r14"
          },
          {
            "addr": "142b6f94a",
            "instruction": "push r13"
          },
          {
            "addr": "142b6f94c",
            "instruction": "push r12"
          },
          {
            "addr": "142b6f94e",
            "instruction": "push rsi"
          },
          {
            "addr": "142b6f94f",
            "instruction": "push rdi"
          },
          {
            "addr": "142b6f950",
            "instruction": "push rbx"
          },
          {
            "addr": "142b6f951",
            "instruction": "sub rsp, 68h"
          },
          {
            "addr": "142b6f955",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "142b6f95c",
            "instruction": "movaps [rsp+638h+var_5E8], xmm6"
          },
          {
            "addr": "142b6f961",
            "instruction": "movdqu xmm0, cs:xmmword_1539AF368",
            "refs": [
              {
                "addr": "0x1539af368",
                "name": "xmmword_1539AF368"
              }
            ]
          },
          {
            "addr": "142b6f969",
            "instruction": "mov rax, [rbp+510h+var_168]"
          },
          {
            "addr": "142b6f970",
            "instruction": "movdqu xmmword ptr [rax], xmm0"
          },
          {
            "addr": "142b6f974",
            "instruction": "movaps xmm6, [rsp+638h+var_5E8]"
          },
          {
            "addr": "142b6f979",
            "instruction": "lea rax, loc_142B6F219",
            "refs": [
              {
                "addr": "0x142b6f219",
                "name": "loc_142B6F219"
              }
            ]
          },
          {
            "addr": "142b6f980",
            "instruction": "add rsp, 68h"
          },
          {
            "addr": "142b6f984",
            "instruction": "pop rbx"
          },
          {
            "addr": "142b6f985",
            "instruction": "pop rdi"
          },
          {
            "addr": "142b6f986",
            "instruction": "pop rsi"
          },
          {
            "addr": "142b6f987",
            "instruction": "pop r12"
          },
          {
            "addr": "142b6f989",
            "instruction": "pop r13"
          },
          {
            "addr": "142b6f98b",
            "instruction": "pop r14"
          },
          {
            "addr": "142b6f98d",
            "instruction": "pop r15"
          },
          {
            "addr": "142b6f98f",
            "instruction": "pop rbp"
          },
          {
            "addr": "142b6f990",
            "instruction": "retn",
            "refs": [
              {
                "addr": "0x142b6f219",
                "name": "loc_142B6F219"
              }
            ]
          },
          {
            "addr": "142b6f9a0",
            "instruction": "mov [rsp+590h+var_580], rdx",
            "label": "loc_142B6F9A0"
          },
          {
            "addr": "142b6f9a5",
            "instruction": "push rbp"
          },
          {
            "addr": "142b6f9a6",
            "instruction": "push r15"
          },
          {
            "addr": "142b6f9a8",
            "instruction": "push r14"
          },
          {
            "addr": "142b6f9aa",
            "instruction": "push r13"
          },
          {
            "addr": "142b6f9ac",
            "instruction": "push r12"
          },
          {
            "addr": "142b6f9ae",
            "instruction": "push rsi"
          },
          {
            "addr": "142b6f9af",
            "instruction": "push rdi"
          },
          {
            "addr": "142b6f9b0",
            "instruction": "push rbx"
          },
          {
            "addr": "142b6f9b1",
            "instruction": "sub rsp, 68h"
          },
          {
            "addr": "142b6f9b5",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "142b6f9bc",
            "instruction": "movaps [rsp+638h+var_5E8], xmm6"
          },
          {
            "addr": "142b6f9c1",
            "instruction": "movdqu xmm0, cs:xmmword_1539AF368",
            "refs": [
              {
                "addr": "0x1539af368",
                "name": "xmmword_1539AF368"
              }
            ]
          },
          {
            "addr": "142b6f9c9",
            "instruction": "mov rax, [rbp+510h+var_168]"
          },
          {
            "addr": "142b6f9d0",
            "instruction": "movdqu xmmword ptr [rax], xmm0"
          },
          {
            "addr": "142b6f9d4",
            "instruction": "movaps xmm6, [rsp+638h+var_5E8]"
          },
          {
            "addr": "142b6f9d9",
            "instruction": "lea rax, loc_142B6F219",
            "refs": [
              {
                "addr": "0x142b6f219",
                "name": "loc_142B6F219"
              }
            ]
          },
          {
            "addr": "142b6f9e0",
            "instruction": "add rsp, 68h"
          },
          {
            "addr": "142b6f9e4",
            "instruction": "pop rbx"
          },
          {
            "addr": "142b6f9e5",
            "instruction": "pop rdi"
          },
          {
            "addr": "142b6f9e6",
            "instruction": "pop rsi"
          },
          {
            "addr": "142b6f9e7",
            "instruction": "pop r12"
          },
          {
            "addr": "142b6f9e9",
            "instruction": "pop r13"
          },
          {
            "addr": "142b6f9eb",
            "instruction": "pop r14"
          },
          {
            "addr": "142b6f9ed",
            "instruction": "pop r15"
          },
          {
            "addr": "142b6f9ef",
            "instruction": "pop rbp"
          },
          {
            "addr": "142b6f9f0",
            "instruction": "retn",
            "refs": [
              {
                "addr": "0x142b6f219",
                "name": "loc_142B6F219"
              }
            ]
          }
        ],
        "stack_frame": [
          {
            "name": "var_5E8",
            "offset": "0x150",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_580",
            "offset": "0x1b8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "Reserved",
            "offset": "0x1c8",
            "size": "0x8",
            "type": "uintptr_t"
          },
          {
            "name": "var_568",
            "offset": "0x1d0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_560",
            "offset": "0x1d8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_558",
            "offset": "0x1e0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_550",
            "offset": "0x1e8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_548",
            "offset": "0x1f0",
            "size": "0x4",
            "type": "_DWORD"
          },
          {
            "name": "var_540",
            "offset": "0x1f8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_538",
            "offset": "0x200",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_530",
            "offset": "0x208",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_528",
            "offset": "0x210",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_516",
            "offset": "0x222",
            "size": "0x2",
            "type": "_WORD"
          },
          {
            "name": "var_514",
            "offset": "0x224",
            "size": "0x4",
            "type": "_DWORD"
          },
          {
            "name": "var_510",
            "offset": "0x228",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_498",
            "offset": "0x2a0",
            "size": "0x4",
            "type": "_DWORD"
          },
          {
            "name": "var_490",
            "offset": "0x2a8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_488",
            "offset": "0x2b0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_480",
            "offset": "0x2b8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_470",
            "offset": "0x2c8",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_468",
            "offset": "0x2d0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_460",
            "offset": "0x2d8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_458",
            "offset": "0x2e0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_450",
            "offset": "0x2e8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_448",
            "offset": "0x2f0",
            "size": "0x4",
            "type": "_DWORD"
          },
          {
            "name": "var_440",
            "offset": "0x2f8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_438",
            "offset": "0x300",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_430",
            "offset": "0x308",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_428",
            "offset": "0x310",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_420",
            "offset": "0x318",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_418",
            "offset": "0x320",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_410",
            "offset": "0x328",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_400",
            "offset": "0x338",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_3F0",
            "offset": "0x348",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_3E0",
            "offset": "0x358",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_3D0",
            "offset": "0x368",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_3C8",
            "offset": "0x370",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_3C0",
            "offset": "0x378",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_3B8",
            "offset": "0x380",
            "size": "0x18",
            "type": "char[24]"
          },
          {
            "name": "var_3A0",
            "offset": "0x398",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_398",
            "offset": "0x3a0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_390",
            "offset": "0x3a8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_388",
            "offset": "0x3b0",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_380",
            "offset": "0x3b8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_378",
            "offset": "0x3c0",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_368",
            "offset": "0x3d0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_360",
            "offset": "0x3d8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_358",
            "offset": "0x3e0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_350",
            "offset": "0x3e8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_348",
            "offset": "0x3f0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_340",
            "offset": "0x3f8",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_338",
            "offset": "0x400",
            "size": "0x8",
            "type": "char[8]"
          },
          {
            "name": "var_330",
            "offset": "0x408",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_320",
            "offset": "0x418",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_318",
            "offset": "0x420",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_310",
            "offset": "0x428",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_308",
            "offset": "0x430",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_300",
            "offset": "0x438",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2F8",
            "offset": "0x440",
            "size": "0x8",
            "type": "_Mtx_t"
          },
          {
            "name": "var_2F0",
            "offset": "0x448",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_2E0",
            "offset": "0x458",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_2C8",
            "offset": "0x470",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2C0",
            "offset": "0x478",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_2B0",
            "offset": "0x488",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_2A8",
            "offset": "0x490",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2A0",
            "offset": "0x498",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_298",
            "offset": "0x4a0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_290",
            "offset": "0x4a8",
            "size": "0x10",
            "type": "void *[2]"
          },
          {
            "name": "var_280",
            "offset": "0x4b8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_270",
            "offset": "0x4c8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_260",
            "offset": "0x4d8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_250",
            "offset": "0x4e8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_240",
            "offset": "0x4f8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_230",
            "offset": "0x508",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "SRWLock",
            "offset": "0x518",
            "size": "0x10",
            "type": "PSRWLOCK[2]"
          },
          {
            "name": "var_210",
            "offset": "0x528",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_200",
            "offset": "0x538",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_1F0",
            "offset": "0x548",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_1E0",
            "offset": "0x558",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_1D0",
            "offset": "0x568",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_170",
            "offset": "0x5c8",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_168",
            "offset": "0x5d0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_160",
            "offset": "0x5d8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_150",
            "offset": "0x5e8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_140",
            "offset": "0x5f8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_128",
            "offset": "0x610",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_120",
            "offset": "0x618",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_110",
            "offset": "0x628",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_108",
            "offset": "0x630",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_100",
            "offset": "0x638",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_F8",
            "offset": "0x640",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_F0",
            "offset": "0x648",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_E0",
            "offset": "0x658",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_D0",
            "offset": "0x668",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_C0",
            "offset": "0x678",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_B0",
            "offset": "0x688",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_9C",
            "offset": "0x69c",
            "size": "0x4",
            "type": "_DWORD"
          },
          {
            "name": "var_98",
            "offset": "0x6a0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_90",
            "offset": "0x6a8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_84",
            "offset": "0x6b4",
            "size": "0x4",
            "type": "_DWORD"
          },
          {
            "name": "var_80",
            "offset": "0x6b8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_72",
            "offset": "0x6c6",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_71",
            "offset": "0x6c7",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "Src",
            "offset": "0x6c8",
            "size": "0x8",
            "type": "void *"
          },
          {
            "name": "var_61",
            "offset": "0x6d7",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_60",
            "offset": "0x6d8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_50",
            "offset": "0x6e8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "__saved_registers",
            "offset": "0x738",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "__return_address",
            "offset": "0x740",
            "size": "0x8",
            "type": "_UNKNOWN *"
          },
          {
            "name": "arg_8",
            "offset": "0x750",
            "size": "0x8",
            "type": "_QWORD"
          }
        ],
        "return_type": "int",
        "arguments": [
          {
            "name": "arg0",
            "type": "__int64 *"
          },
          {
            "name": "arg1",
            "type": "__m128i *"
          }
        ]
      },
      "instruction_count": 64,
      "total_instructions": null,
      "cursor": {
        "done": true
      }
    }
  ]
}
```
