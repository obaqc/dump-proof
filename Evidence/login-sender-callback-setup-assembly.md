# Sender assignment callback setup assembly range

Windows Client 26.70.i64; session ab1c78d6; AMD64. Bounded range in sub_142AF68D0, not a complete function.

```json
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
        "start": "0x142AF8F80",
        "end": "0x142AF9300",
        "offset": 0,
        "count": 400,
        "max_scan_insns": 500,
        "allow_broad": false
      },
      "ranges": [
        {
          "start": "0x142af8f80",
          "end": "0x142af9300"
        }
      ],
      "matches": [
        {
          "addr": "0x142af8f80",
          "disasm": "test rax, rax",
          "fn": {
            "addr": "0x142af68d0",
            "name": "sub_142AF68D0",
            "size": "0xd2c7"
          }
        },
        {
          "addr": "0x142af8f81",
          "disasm": "jz loc_142B03130",
          "fn": {
            "addr": "0x142af68d0",
            "name": "sub_142AF68D0",
            "size": "0xd2c7"
          }
        },
        {
          "addr": "0x142af8f87",
          "disasm": "lea rax, off_15045F390",
          "fn": {
            "addr": "0x142af68d0",
            "name": "sub_142AF68D0",
            "size": "0xd2c7"
          }
        },
        {
          "addr": "0x142af8f8e",
          "disasm": "mov [rdi], rax",
          "fn": {
            "addr": "0x142af68d0",
            "name": "sub_142AF68D0",
            "size": "0xd2c7"
          }
        },
        {
          "addr": "0x142af8f91",
          "disasm": "mov rcx, [rbp+680h+var_60]",
          "fn": {
            "addr": "0x142af68d0",
            "name": "sub_142AF68D0",
            "size": "0xd2c7"
          }
        },
        {
          "addr": "0x142af8f98",
          "disasm": "mov [rcx+3D8h], rdi",
          "fn": {
            "addr": "0x142af68d0",
            "name": "sub_142AF68D0",
            "size": "0xd2c7"
          }
        },
        {
          "addr": "0x142af8f9f",
          "disasm": "lea rax, [rcx+3E0h]",
          "fn": {
            "addr": "0x142af68d0",
            "name": "sub_142AF68D0",
            "size": "0xd2c7"
          }
        },
        {
          "addr": "0x142af8fa6",
          "disasm": "mov [rbp+680h+var_588], rax",
          "fn": {
            "addr": "0x142af68d0",
            "name": "sub_142AF68D0",
            "size": "0xd2c7"
          }
        },
        {
          "addr": "0x142af8fad",
          "disasm": "lea rax, [rcx+3E8h]",
          "fn": {
            "addr": "0x142af68d0",
            "name": "sub_142AF68D0",
            "size": "0xd2c7"
          }
        },
        {
          "addr": "0x142af8fb4",
          "disasm": "mov [rbp+680h+var_580], rax",
          "fn": {
            "addr": "0x142af68d0",
            "name": "sub_142AF68D0",
            "size": "0xd2c7"
          }
        },
        {
          "addr": "0x142af8fbb",
          "disasm": "pxor xmm0, xmm0",
          "fn": {
            "addr": "0x142af68d0",
            "name": "sub_142AF68D0",
            "size": "0xd2c7"
          }
        },
        {
          "addr": "0x142af8fbf",
          "disasm": "movdqu xmmword ptr [rcx+3E0h], xmm0",
          "fn": {
            "addr": "0x142af68d0",
            "name": "sub_142AF68D0",
            "size": "0xd2c7"
          }
        },
        {
          "addr": "0x142af8fc7",
          "disasm": "movzx eax, byte ptr [r12+70h]",
          "fn": {
            "addr": "0x142af68d0",
            "name": "sub_142AF68D0",
            "size": "0xd2c7"
          }
        },
        {
          "addr": "0x142af8fcd",
          "disasm": "mov [rcx+3F0h], al",
          "fn": {
            "addr": "0x142af68d0",
            "name": "sub_142AF68D0",
            "size": "0xd2c7"
          }
        },
        {
          "addr": "0x142af8fd3",
          "disasm": "movzx eax, byte ptr [r12+71h]",
          "fn": {
            "addr": "0x142af68d0",
            "name": "sub_142AF68D0",
            "size": "0xd2c7"
          }
        },
        {
          "addr": "0x142af8fd9",
          "disasm": "mov [rcx+3F1h], al",
          "fn": {
            "addr": "0x142af68d0",
            "name": "sub_142AF68D0",
            "size": "0xd2c7"
          }
        },
        {
          "addr": "0x142af8fdf",
          "disasm": "lea rax, [rcx+3F8h]",
          "fn": {
            "addr": "0x142af68d0",
            "name": "sub_142AF68D0",
            "size": "0xd2c7"
          }
        },
        {
          "addr": "0x142af8fe6",
          "disasm": "mov [rbp+680h+var_368], rax",
          "fn": {
            "addr": "0x142af68d0",
            "name": "sub_142AF68D0",
            "size": "0xd2c7"
          }
        },
        {
          "addr": "0x142af8fed",
          "disasm": "mov qword ptr [rcx+3F8h], 0",
          "fn": {
            "addr": "0x142af68d0",
            "name": "sub_142AF68D0",
            "size": "0xd2c7"
          }
        },
        {
          "addr": "0x142af8ff8",
          "disasm": "mov rcx, cs:off_1538E3BF8",
          "fn": {
            "addr": "0x142af68d0",
            "name": "sub_142AF68D0",
            "size": "0xd2c7"
          }
        },
        {
          "addr": "0x142af8fff",
          "disasm": "mov rax, [rcx]",
          "fn": {
            "addr": "0x142af68d0",
            "name": "sub_142AF68D0",
            "size": "0xd2c7"
          }
        },
        {
          "addr": "0x142af9002",
          "disasm": "mov rax, [rax+8]",
          "fn": {
            "addr": "0x142af68d0",
            "name": "sub_142AF68D0",
            "size": "0xd2c7"
          }
        },
        {
          "addr": "0x142af9006",
          "disasm": "mov edx, 38h ; '8'",
          "fn": {
            "addr": "0x142af68d0",
            "name": "sub_142AF68D0",
            "size": "0xd2c7"
          }
        },
        {
          "addr": "0x142af900b",
          "disasm": "call cs:__guard_dispatch_icall_fptr",
          "fn": {
            "addr": "0x142af68d0",
            "name": "sub_142AF68D0",
            "size": "0xd2c7"
          }
        },
        {
          "addr": "0x142af9011",
          "disasm": "nop",
          "fn": {
            "addr": "0x142af68d0",
            "name": "sub_142AF68D0",
            "size": "0xd2c7"
          }
        },
        {
          "addr": "0x142af9012",
          "disasm": "mov rdi, rax",
          "fn": {
            "addr": "0x142af68d0",
            "name": "sub_142AF68D0",
            "size": "0xd2c7"
          }
        },
        {
          "addr": "0x142af9015",
          "disasm": "test rax, rax",
          "fn": {
            "addr": "0x142af68d0",
            "name": "sub_142AF68D0",
            "size": "0xd2c7"
          }
        },
        {
          "addr": "0x142af9018",
          "disasm": "jz loc_142B03140",
          "fn": {
            "addr": "0x142af68d0",
            "name": "sub_142AF68D0",
            "size": "0xd2c7"
          }
        },
        {
          "addr": "0x142af901e",
          "disasm": "pxor xmm0, xmm0",
          "fn": {
            "addr": "0x142af68d0",
            "name": "sub_142AF68D0",
            "size": "0xd2c7"
          }
        },
        {
          "addr": "0x142af9022",
          "disasm": "movdqu xmmword ptr [rdi+20h], xmm0",
          "fn": {
            "addr": "0x142af68d0",
            "name": "sub_142AF68D0",
            "size": "0xd2c7"
          }
        },
        {
          "addr": "0x142af9027",
          "disasm": "movdqu xmmword ptr [rdi+10h], xmm0",
          "fn": {
            "addr": "0x142af68d0",
            "name": "sub_142AF68D0",
            "size": "0xd2c7"
          }
        },
        {
          "addr": "0x142af902c",
          "disasm": "movdqu xmmword ptr [rdi], xmm0",
          "fn": {
            "addr": "0x142af68d0",
            "name": "sub_142AF68D0",
            "size": "0xd2c7"
          }
        },
        {
          "addr": "0x142af9030",
          "disasm": "mov qword ptr [rdi+30h], 0",
          "fn": {
            "addr": "0x142af68d0",
            "name": "sub_142AF68D0",
            "size": "0xd2c7"
          }
        },
        {
          "addr": "0x142af9038",
          "disasm": "mov [rbp+680h+SRWLock], rdi",
          "fn": {
            "addr": "0x142af68d0",
            "name": "sub_142AF68D0",
            "size": "0xd2c7"
          }
        },
        {
          "addr": "0x142af903f",
          "disasm": "mov rcx, cs:off_1538E3BF8",
          "fn": {
            "addr": "0x142af68d0",
            "name": "sub_142AF68D0",
            "size": "0xd2c7"
          }
        },
        {
          "addr": "0x142af9046",
          "disasm": "mov rax, [rcx]",
          "fn": {
            "addr": "0x142af68d0",
            "name": "sub_142AF68D0",
            "size": "0xd2c7"
          }
        },
        {
          "addr": "0x142af9049",
          "disasm": "mov rax, [rax+8]",
          "fn": {
            "addr": "0x142af68d0",
            "name": "sub_142AF68D0",
            "size": "0xd2c7"
          }
        },
        {
          "addr": "0x142af904d",
          "disasm": "mov edx, 18h",
          "fn": {
            "addr": "0x142af68d0",
            "name": "sub_142AF68D0",
            "size": "0xd2c7"
          }
        },
        {
          "addr": "0x142af9052",
          "disasm": "call cs:__guard_dispatch_icall_fptr",
          "fn": {
            "addr": "0x142af68d0",
            "name": "sub_142AF68D0",
            "size": "0xd2c7"
          }
        },
        {
          "addr": "0x142af9058",
          "disasm": "nop",
          "fn": {
            "addr": "0x142af68d0",
            "name": "sub_142AF68D0",
            "size": "0xd2c7"
          }
        },
        {
          "addr": "0x142af9059",
          "disasm": "mov rbx, rax",
          "fn": {
            "addr": "0x142af68d0",
            "name": "sub_142AF68D0",
            "size": "0xd2c7"
          }
        },
        {
          "addr": "0x142af905c",
          "disasm": "test rax, rax",
          "fn": {
            "addr": "0x142af68d0",
            "name": "sub_142AF68D0",
            "size": "0xd2c7"
          }
        },
        {
          "addr": "0x142af905f",
          "disasm": "jz loc_142B03150",
          "fn": {
            "addr": "0x142af68d0",
            "name": "sub_142AF68D0",
            "size": "0xd2c7"
          }
        },
        {
          "addr": "0x142af9065",
          "disasm": "mov [rbp+680h+var_68], rbx",
          "fn": {
            "addr": "0x142af68d0",
            "name": "sub_142AF68D0",
            "size": "0xd2c7"
          }
        },
        {
          "addr": "0x142af906c",
          "disasm": "mov [rbx], r13",
          "fn": {
            "addr": "0x142af68d0",
            "name": "sub_142AF68D0",
            "size": "0xd2c7"
          }
        },
        {
          "addr": "0x142af906f",
          "disasm": "mov rcx, cs:off_1538E3BF8",
          "fn": {
            "addr": "0x142af68d0",
            "name": "sub_142AF68D0",
            "size": "0xd2c7"
          }
        },
        {
          "addr": "0x142af9076",
          "disasm": "mov rax, [rcx]",
          "fn": {
            "addr": "0x142af68d0",
            "name": "sub_142AF68D0",
            "size": "0xd2c7"
          }
        },
        {
          "addr": "0x142af9079",
          "disasm": "mov rax, [rax+8]",
          "fn": {
            "addr": "0x142af68d0",
            "name": "sub_142AF68D0",
            "size": "0xd2c7"
          }
        },
        {
          "addr": "0x142af907d",
          "disasm": "mov edx, 18h",
          "fn": {
            "addr": "0x142af68d0",
            "name": "sub_142AF68D0",
            "size": "0xd2c7"
          }
        },
        {
          "addr": "0x142af9082",
          "disasm": "call cs:__guard_dispatch_icall_fptr",
          "fn": {
            "addr": "0x142af68d0",
            "name": "sub_142AF68D0",
            "size": "0xd2c7"
          }
        },
        {
          "addr": "0x142af9088",
          "disasm": "nop",
          "fn": {
            "addr": "0x142af68d0",
            "name": "sub_142AF68D0",
            "size": "0xd2c7"
          }
        },
        {
          "addr": "0x142af9089",
          "disasm": "mov rbx, rax",
          "fn": {
            "addr": "0x142af68d0",
            "name": "sub_142AF68D0",
            "size": "0xd2c7"
          }
        },
        {
          "addr": "0x142af908c",
          "disasm": "test rax, rax",
          "fn": {
            "addr": "0x142af68d0",
            "name": "sub_142AF68D0",
            "size": "0xd2c7"
          }
        },
        {
          "addr": "0x142af908f",
          "disasm": "jz loc_142B03160",
          "fn": {
            "addr": "0x142af68d0",
            "name": "sub_142AF68D0",
            "size": "0xd2c7"
          }
        },
        {
          "addr": "0x142af9095",
          "disasm": "mov rcx, [rbp+680h+var_60]",
          "fn": {
            "addr": "0x142af68d0",
            "name": "sub_142AF68D0",
            "size": "0xd2c7"
          }
        },
        {
          "addr": "0x142af909c",
          "disasm": "lea rax, [rcx+400h]",
          "fn": {
            "addr": "0x142af68d0",
            "name": "sub_142AF68D0",
            "size": "0xd2c7"
          }
        },
        {
          "addr": "0x142af90a3",
          "disasm": "mov [rbp+680h+var_318], rax",
          "fn": {
            "addr": "0x142af68d0",
            "name": "sub_142AF68D0",
            "size": "0xd2c7"
          }
        },
        {
          "addr": "0x142af90aa",
          "disasm": "mov [rbx+8], r15",
          "fn": {
            "addr": "0x142af68d0",
            "name": "sub_142AF68D0",
            "size": "0xd2c7"
          }
        },
        {
          "addr": "0x142af90ae",
          "disasm": "mov [rbx], rsi",
          "fn": {
            "addr": "0x142af68d0",
            "name": "sub_142AF68D0",
            "size": "0xd2c7"
          }
        },
        {
          "addr": "0x142af90b1",
          "disasm": "mov rax, rbx",
          "fn": {
            "addr": "0x142af68d0",
            "name": "sub_142AF68D0",
            "size": "0xd2c7"
          }
        },
        {
          "addr": "0x142af90b4",
          "disasm": "add rax, 10h",
          "fn": {
            "addr": "0x142af68d0",
            "name": "sub_142AF68D0",
            "size": "0xd2c7"
          }
        },
        {
          "addr": "0x142af90b8",
          "disasm": "mov byte ptr [rbx+10h], 1",
          "fn": {
            "addr": "0x142af68d0",
            "name": "sub_142AF68D0",
            "size": "0xd2c7"
          }
        },
        {
          "addr": "0x142af90bc",
          "disasm": "mov rdx, [rbp+680h+var_68]",
          "fn": {
            "addr": "0x142af68d0",
            "name": "sub_142AF68D0",
            "size": "0xd2c7"
          }
        },
        {
          "addr": "0x142af90c3",
          "disasm": "mov [rdx+8], rax",
          "fn": {
            "addr": "0x142af68d0",
            "name": "sub_142AF68D0",
            "size": "0xd2c7"
          }
        },
        {
          "addr": "0x142af90c7",
          "disasm": "mov [rdx+10h], rbx",
          "fn": {
            "addr": "0x142af68d0",
            "name": "sub_142AF68D0",
            "size": "0xd2c7"
          }
        },
        {
          "addr": "0x142af90cb",
          "disasm": "mov [rcx+400h], rdx",
          "fn": {
            "addr": "0x142af68d0",
            "name": "sub_142AF68D0",
            "size": "0xd2c7"
          }
        },
        {
          "addr": "0x142af90d2",
          "disasm": "mov [rcx+408h], rdi",
          "fn": {
            "addr": "0x142af68d0",
            "name": "sub_142AF68D0",
            "size": "0xd2c7"
          }
        },
        {
          "addr": "0x142af90d9",
          "disasm": "movzx ebx, byte ptr [r12+141h]",
          "fn": {
            "addr": "0x142af68d0",
            "name": "sub_142AF68D0",
            "size": "0xd2c7"
          }
        },
        {
          "addr": "0x142af90e2",
          "disasm": "mov rcx, cs:off_1538E3BF8",
          "fn": {
            "addr": "0x142af68d0",
            "name": "sub_142AF68D0",
            "size": "0xd2c7"
          }
        },
        {
          "addr": "0x142af90e9",
          "disasm": "mov rax, [rcx]",
          "fn": {
            "addr": "0x142af68d0",
            "name": "sub_142AF68D0",
            "size": "0xd2c7"
          }
        },
        {
          "addr": "0x142af90ec",
          "disasm": "mov rax, [rax+8]",
          "fn": {
            "addr": "0x142af68d0",
            "name": "sub_142AF68D0",
            "size": "0xd2c7"
          }
        },
        {
          "addr": "0x142af90f0",
          "disasm": "cmp bl, 1",
          "fn": {
            "addr": "0x142af68d0",
            "name": "sub_142AF68D0",
            "size": "0xd2c7"
          }
        },
        {
          "addr": "0x142af90f3",
          "disasm": "mov byte ptr [rbp+680h+var_138], bl",
          "fn": {
            "addr": "0x142af68d0",
            "name": "sub_142AF68D0",
            "size": "0xd2c7"
          }
        },
        {
          "addr": "0x142af90f9",
          "disasm": "jnz loc_142AF91A6",
          "fn": {
            "addr": "0x142af68d0",
            "name": "sub_142AF68D0",
            "size": "0xd2c7"
          }
        },
        {
          "addr": "0x142af90ff",
          "disasm": "mov edx, 20h ; ' '",
          "fn": {
            "addr": "0x142af68d0",
            "name": "sub_142AF68D0",
            "size": "0xd2c7"
          }
        },
        {
          "addr": "0x142af9104",
          "disasm": "call cs:__guard_dispatch_icall_fptr",
          "fn": {
            "addr": "0x142af68d0",
            "name": "sub_142AF68D0",
            "size": "0xd2c7"
          }
        },
        {
          "addr": "0x142af910a",
          "disasm": "nop",
          "fn": {
            "addr": "0x142af68d0",
            "name": "sub_142AF68D0",
            "size": "0xd2c7"
          }
        },
        {
          "addr": "0x142af910b",
          "disasm": "mov rdi, rax",
          "fn": {
            "addr": "0x142af68d0",
            "name": "sub_142AF68D0",
            "size": "0xd2c7"
          }
        },
        {
          "addr": "0x142af910e",
          "disasm": "test rax, rax",
          "fn": {
            "addr": "0x142af68d0",
            "name": "sub_142AF68D0",
            "size": "0xd2c7"
          }
        },
        {
          "addr": "0x142af9111",
          "disasm": "jz loc_142B03884",
          "fn": {
            "addr": "0x142af68d0",
            "name": "sub_142AF68D0",
            "size": "0xd2c7"
          }
        },
        {
          "addr": "0x142af9117",
          "disasm": "lea rax, off_15045F730",
          "fn": {
            "addr": "0x142af68d0",
            "name": "sub_142AF68D0",
            "size": "0xd2c7"
          }
        },
        {
          "addr": "0x142af911e",
          "disasm": "mov [rdi], rax",
          "fn": {
            "addr": "0x142af68d0",
            "name": "sub_142AF68D0",
            "size": "0xd2c7"
          }
        },
        {
          "addr": "0x142af9121",
          "disasm": "pxor xmm0, xmm0",
          "fn": {
            "addr": "0x142af68d0",
            "name": "sub_142AF68D0",
            "size": "0xd2c7"
          }
        },
        {
          "addr": "0x142af9125",
          "disasm": "movdqu xmmword ptr [rdi+8], xmm0",
          "fn": {
            "addr": "0x142af68d0",
            "name": "sub_142AF68D0",
            "size": "0xd2c7"
          }
        },
        {
          "addr": "0x142af912a",
          "disasm": "mov qword ptr [rdi+18h], 0",
          "fn": {
            "addr": "0x142af68d0",
            "name": "sub_142AF68D0",
            "size": "0xd2c7"
          }
        },
        {
          "addr": "0x142af9132",
          "disasm": "mov rcx, [rbp+680h+var_60]",
          "fn": {
            "addr": "0x142af68d0",
            "name": "sub_142AF68D0",
            "size": "0xd2c7"
          }
        },
        {
          "addr": "0x142af9139",
          "disasm": "mov rax, [rcx+10h]",
          "fn": {
            "addr": "0x142af68d0",
            "name": "sub_142AF68D0",
            "size": "0xd2c7"
          }
        },
        {
          "addr": "0x142af913d",
          "disasm": "test rax, rax",
          "fn": {
            "addr": "0x142af68d0",
            "name": "sub_142AF68D0",
            "size": "0xd2c7"
          }
        },
        {
          "addr": "0x142af9140",
          "disasm": "jz loc_142AF924D",
          "fn": {
            "addr": "0x142af68d0",
            "name": "sub_142AF68D0",
            "size": "0xd2c7"
          }
        },
        {
          "addr": "0x142af9146",
          "disasm": "lock inc dword ptr [rax+8]",
          "fn": {
            "addr": "0x142af68d0",
            "name": "sub_142AF68D0",
            "size": "0xd2c7"
          }
        },
        {
          "addr": "0x142af914a",
          "disasm": "mov rbx, [rdi+10h]",
          "fn": {
            "addr": "0x142af68d0",
            "name": "sub_142AF68D0",
            "size": "0xd2c7"
          }
        },
        {
          "addr": "0x142af914e",
          "disasm": "movdqu xmm0, xmmword ptr [rcx+8]",
          "fn": {
            "addr": "0x142af68d0",
            "name": "sub_142AF68D0",
            "size": "0xd2c7"
          }
        },
        {
          "addr": "0x142af9153",
          "disasm": "mov rax, [rcx+8]",
          "fn": {
            "addr": "0x142af68d0",
            "name": "sub_142AF68D0",
            "size": "0xd2c7"
          }
        },
        {
          "addr": "0x142af9157",
          "disasm": "movdqu xmmword ptr [rdi+8], xmm0",
          "fn": {
            "addr": "0x142af68d0",
            "name": "sub_142AF68D0",
            "size": "0xd2c7"
          }
        },
        {
          "addr": "0x142af915c",
          "disasm": "test rbx, rbx",
          "fn": {
            "addr": "0x142af68d0",
            "name": "sub_142AF68D0",
            "size": "0xd2c7"
          }
        },
        {
          "addr": "0x142af915f",
          "disasm": "jz loc_142AF925D",
          "fn": {
            "addr": "0x142af68d0",
            "name": "sub_142AF68D0",
            "size": "0xd2c7"
          }
        },
        {
          "addr": "0x142af9165",
          "disasm": "mov rsi, rdi",
          "fn": {
            "addr": "0x142af68d0",
            "name": "sub_142AF68D0",
            "size": "0xd2c7"
          }
        },
        {
          "addr": "0x142af9168",
          "disasm": "add rsi, 8",
          "fn": {
            "addr": "0x142af68d0",
            "name": "sub_142AF68D0",
            "size": "0xd2c7"
          }
        },
        {
          "addr": "0x142af916c",
          "disasm": "lock dec dword ptr [rbx+8]",
          "fn": {
            "addr": "0x142af68d0",
            "name": "sub_142AF68D0",
            "size": "0xd2c7"
          }
        },
        {
          "addr": "0x142af9170",
          "disasm": "jnz short loc_142AF9197",
          "fn": {
            "addr": "0x142af68d0",
            "name": "sub_142AF68D0",
            "size": "0xd2c7"
          }
        },
        {
          "addr": "0x142af9172",
          "disasm": "mov rax, [rbx]",
          "fn": {
            "addr": "0x142af68d0",
            "name": "sub_142AF68D0",
            "size": "0xd2c7"
          }
        },
        {
          "addr": "0x142af9175",
          "disasm": "mov rax, [rax]",
          "fn": {
            "addr": "0x142af68d0",
            "name": "sub_142AF68D0",
            "size": "0xd2c7"
          }
        },
        {
          "addr": "0x142af9178",
          "disasm": "mov rcx, rbx",
          "fn": {
            "addr": "0x142af68d0",
            "name": "sub_142AF68D0",
            "size": "0xd2c7"
          }
        },
        {
          "addr": "0x142af917b",
          "disasm": "call cs:__guard_dispatch_icall_fptr",
          "fn": {
            "addr": "0x142af68d0",
            "name": "sub_142AF68D0",
            "size": "0xd2c7"
          }
        },
        {
          "addr": "0x142af9181",
          "disasm": "lock dec dword ptr [rbx+0Ch]",
          "fn": {
            "addr": "0x142af68d0",
            "name": "sub_142AF68D0",
            "size": "0xd2c7"
          }
        },
        {
          "addr": "0x142af9185",
          "disasm": "jnz short loc_142AF9197",
          "fn": {
            "addr": "0x142af68d0",
            "name": "sub_142AF68D0",
            "size": "0xd2c7"
          }
        },
        {
          "addr": "0x142af9187",
          "disasm": "mov rax, [rbx]",
          "fn": {
            "addr": "0x142af68d0",
            "name": "sub_142AF68D0",
            "size": "0xd2c7"
          }
        },
        {
          "addr": "0x142af918a",
          "disasm": "mov rax, [rax+8]",
          "fn": {
            "addr": "0x142af68d0",
            "name": "sub_142AF68D0",
            "size": "0xd2c7"
          }
        },
        {
          "addr": "0x142af918e",
          "disasm": "mov rcx, rbx",
          "fn": {
            "addr": "0x142af68d0",
            "name": "sub_142AF68D0",
            "size": "0xd2c7"
          }
        },
        {
          "addr": "0x142af9191",
          "disasm": "call cs:__guard_dispatch_icall_fptr",
          "fn": {
            "addr": "0x142af68d0",
            "name": "sub_142AF68D0",
            "size": "0xd2c7"
          }
        },
        {
          "addr": "0x142af9197",
          "disasm": "mov rax, [rsi]",
          "fn": {
            "addr": "0x142af68d0",
            "name": "sub_142AF68D0",
            "size": "0xd2c7"
          }
        },
        {
          "addr": "0x142af919a",
          "disasm": "lea rsi, off_150270C00",
          "fn": {
            "addr": "0x142af68d0",
            "name": "sub_142AF68D0",
            "size": "0xd2c7"
          }
        },
        {
          "addr": "0x142af91a1",
          "disasm": "jmp loc_142AF925D",
          "fn": {
            "addr": "0x142af68d0",
            "name": "sub_142AF68D0",
            "size": "0xd2c7"
          }
        },
        {
          "addr": "0x142af91a6",
          "disasm": "mov edx, 20h ; ' '",
          "fn": {
            "addr": "0x142af68d0",
            "name": "sub_142AF68D0",
            "size": "0xd2c7"
          }
        },
        {
          "addr": "0x142af91ab",
          "disasm": "call cs:__guard_dispatch_icall_fptr",
          "fn": {
            "addr": "0x142af68d0",
            "name": "sub_142AF68D0",
            "size": "0xd2c7"
          }
        },
        {
          "addr": "0x142af91b1",
          "disasm": "nop",
          "fn": {
            "addr": "0x142af68d0",
            "name": "sub_142AF68D0",
            "size": "0xd2c7"
          }
        },
        {
          "addr": "0x142af91b2",
          "disasm": "mov rdi, rax",
          "fn": {
            "addr": "0x142af68d0",
            "name": "sub_142AF68D0",
            "size": "0xd2c7"
          }
        },
        {
          "addr": "0x142af91b5",
          "disasm": "test rax, rax",
          "fn": {
            "addr": "0x142af68d0",
            "name": "sub_142AF68D0",
            "size": "0xd2c7"
          }
        },
        {
          "addr": "0x142af91b8",
          "disasm": "jz loc_142B03894",
          "fn": {
            "addr": "0x142af68d0",
            "name": "sub_142AF68D0",
            "size": "0xd2c7"
          }
        },
        {
          "addr": "0x142af91be",
          "disasm": "lea rax, off_1503808C0",
          "fn": {
            "addr": "0x142af68d0",
            "name": "sub_142AF68D0",
            "size": "0xd2c7"
          }
        },
        {
          "addr": "0x142af91c5",
          "disasm": "mov [rdi], rax",
          "fn": {
            "addr": "0x142af68d0",
            "name": "sub_142AF68D0",
            "size": "0xd2c7"
          }
        },
        {
          "addr": "0x142af91c8",
          "disasm": "pxor xmm0, xmm0",
          "fn": {
            "addr": "0x142af68d0",
            "name": "sub_142AF68D0",
            "size": "0xd2c7"
          }
        },
        {
          "addr": "0x142af91cc",
          "disasm": "movdqu xmmword ptr [rdi+8], xmm0",
          "fn": {
            "addr": "0x142af68d0",
            "name": "sub_142AF68D0",
            "size": "0xd2c7"
          }
        },
        {
          "addr": "0x142af91d1",
          "disasm": "mov qword ptr [rdi+18h], 0",
          "fn": {
            "addr": "0x142af68d0",
            "name": "sub_142AF68D0",
            "size": "0xd2c7"
          }
        },
        {
          "addr": "0x142af91d9",
          "disasm": "mov rcx, [rbp+680h+var_60]",
          "fn": {
            "addr": "0x142af68d0",
            "name": "sub_142AF68D0",
            "size": "0xd2c7"
          }
        },
        {
          "addr": "0x142af91e0",
          "disasm": "mov rax, [rcx+10h]",
          "fn": {
            "addr": "0x142af68d0",
            "name": "sub_142AF68D0",
            "size": "0xd2c7"
          }
        },
        {
          "addr": "0x142af91e4",
          "disasm": "test rax, rax",
          "fn": {
            "addr": "0x142af68d0",
            "name": "sub_142AF68D0",
            "size": "0xd2c7"
          }
        },
        {
          "addr": "0x142af91e7",
          "disasm": "jz loc_142AF9345",
          "fn": {
            "addr": "0x142af68d0",
            "name": "sub_142AF68D0",
            "size": "0xd2c7"
          }
        },
        {
          "addr": "0x142af91ed",
          "disasm": "lock inc dword ptr [rax+8]",
          "fn": {
            "addr": "0x142af68d0",
            "name": "sub_142AF68D0",
            "size": "0xd2c7"
          }
        },
        {
          "addr": "0x142af91f1",
          "disasm": "mov rbx, [rdi+10h]",
          "fn": {
            "addr": "0x142af68d0",
            "name": "sub_142AF68D0",
            "size": "0xd2c7"
          }
        },
        {
          "addr": "0x142af91f5",
          "disasm": "movdqu xmm0, xmmword ptr [rcx+8]",
          "fn": {
            "addr": "0x142af68d0",
            "name": "sub_142AF68D0",
            "size": "0xd2c7"
          }
        },
        {
          "addr": "0x142af91fa",
          "disasm": "mov rax, [rcx+8]",
          "fn": {
            "addr": "0x142af68d0",
            "name": "sub_142AF68D0",
            "size": "0xd2c7"
          }
        },
        {
          "addr": "0x142af91fe",
          "disasm": "movdqu xmmword ptr [rdi+8], xmm0",
          "fn": {
            "addr": "0x142af68d0",
            "name": "sub_142AF68D0",
            "size": "0xd2c7"
          }
        },
        {
          "addr": "0x142af9203",
          "disasm": "test rbx, rbx",
          "fn": {
            "addr": "0x142af68d0",
            "name": "sub_142AF68D0",
            "size": "0xd2c7"
          }
        },
        {
          "addr": "0x142af9206",
          "disasm": "jz loc_142AF9355",
          "fn": {
            "addr": "0x142af68d0",
            "name": "sub_142AF68D0",
            "size": "0xd2c7"
          }
        },
        {
          "addr": "0x142af920c",
          "disasm": "mov rsi, rdi",
          "fn": {
            "addr": "0x142af68d0",
            "name": "sub_142AF68D0",
            "size": "0xd2c7"
          }
        },
        {
          "addr": "0x142af920f",
          "disasm": "add rsi, 8",
          "fn": {
            "addr": "0x142af68d0",
            "name": "sub_142AF68D0",
            "size": "0xd2c7"
          }
        },
        {
          "addr": "0x142af9213",
          "disasm": "lock dec dword ptr [rbx+8]",
          "fn": {
            "addr": "0x142af68d0",
            "name": "sub_142AF68D0",
            "size": "0xd2c7"
          }
        },
        {
          "addr": "0x142af9217",
          "disasm": "jnz short loc_142AF923E",
          "fn": {
            "addr": "0x142af68d0",
            "name": "sub_142AF68D0",
            "size": "0xd2c7"
          }
        },
        {
          "addr": "0x142af9219",
          "disasm": "mov rax, [rbx]",
          "fn": {
            "addr": "0x142af68d0",
            "name": "sub_142AF68D0",
            "size": "0xd2c7"
          }
        },
        {
          "addr": "0x142af921c",
          "disasm": "mov rax, [rax]",
          "fn": {
            "addr": "0x142af68d0",
            "name": "sub_142AF68D0",
            "size": "0xd2c7"
          }
        },
        {
          "addr": "0x142af921f",
          "disasm": "mov rcx, rbx",
          "fn": {
            "addr": "0x142af68d0",
            "name": "sub_142AF68D0",
            "size": "0xd2c7"
          }
        },
        {
          "addr": "0x142af9222",
          "disasm": "call cs:__guard_dispatch_icall_fptr",
          "fn": {
            "addr": "0x142af68d0",
            "name": "sub_142AF68D0",
            "size": "0xd2c7"
          }
        },
        {
          "addr": "0x142af9228",
          "disasm": "lock dec dword ptr [rbx+0Ch]",
          "fn": {
            "addr": "0x142af68d0",
            "name": "sub_142AF68D0",
            "size": "0xd2c7"
          }
        },
        {
          "addr": "0x142af922c",
          "disasm": "jnz short loc_142AF923E",
          "fn": {
            "addr": "0x142af68d0",
            "name": "sub_142AF68D0",
            "size": "0xd2c7"
          }
        },
        {
          "addr": "0x142af922e",
          "disasm": "mov rax, [rbx]",
          "fn": {
            "addr": "0x142af68d0",
            "name": "sub_142AF68D0",
            "size": "0xd2c7"
          }
        },
        {
          "addr": "0x142af9231",
          "disasm": "mov rax, [rax+8]",
          "fn": {
            "addr": "0x142af68d0",
            "name": "sub_142AF68D0",
            "size": "0xd2c7"
          }
        },
        {
          "addr": "0x142af9235",
          "disasm": "mov rcx, rbx",
          "fn": {
            "addr": "0x142af68d0",
            "name": "sub_142AF68D0",
            "size": "0xd2c7"
          }
        },
        {
          "addr": "0x142af9238",
          "disasm": "call cs:__guard_dispatch_icall_fptr",
          "fn": {
            "addr": "0x142af68d0",
            "name": "sub_142AF68D0",
            "size": "0xd2c7"
          }
        },
        {
          "addr": "0x142af923e",
          "disasm": "mov rax, [rsi]",
          "fn": {
            "addr": "0x142af68d0",
            "name": "sub_142AF68D0",
            "size": "0xd2c7"
          }
        },
        {
          "addr": "0x142af9241",
          "disasm": "lea rsi, off_150270C00",
          "fn": {
            "addr": "0x142af68d0",
            "name": "sub_142AF68D0",
            "size": "0xd2c7"
          }
        },
        {
          "addr": "0x142af9248",
          "disasm": "jmp loc_142AF9355",
          "fn": {
            "addr": "0x142af68d0",
            "name": "sub_142AF68D0",
            "size": "0xd2c7"
          }
        },
        {
          "addr": "0x142af924d",
          "disasm": "mov rax, [rcx+8]",
          "fn": {
            "addr": "0x142af68d0",
            "name": "sub_142AF68D0",
            "size": "0xd2c7"
          }
        },
        {
          "addr": "0x142af9251",
          "disasm": "mov [rdi+8], rax",
          "fn": {
            "addr": "0x142af68d0",
            "name": "sub_142AF68D0",
            "size": "0xd2c7"
          }
        },
        {
          "addr": "0x142af9255",
          "disasm": "mov qword ptr [rdi+10h], 0",
          "fn": {
            "addr": "0x142af68d0",
            "name": "sub_142AF68D0",
            "size": "0xd2c7"
          }
        },
        {
          "addr": "0x142af925d",
          "disasm": "test rax, rax",
          "fn": {
            "addr": "0x142af68d0",
            "name": "sub_142AF68D0",
            "size": "0xd2c7"
          }
        },
        {
          "addr": "0x142af9260",
          "disasm": "jz loc_142B02E06",
          "fn": {
            "addr": "0x142af68d0",
            "name": "sub_142AF68D0",
            "size": "0xd2c7"
          }
        },
        {
          "addr": "0x142af9266",
          "disasm": "mov rcx, [rbp+680h+var_60]",
          "fn": {
            "addr": "0x142af68d0",
            "name": "sub_142AF68D0",
            "size": "0xd2c7"
          }
        },
        {
          "addr": "0x142af926d",
          "disasm": "mov [rdi+18h], rcx",
          "fn": {
            "addr": "0x142af68d0",
            "name": "sub_142AF68D0",
            "size": "0xd2c7"
          }
        },
        {
          "addr": "0x142af9271",
          "disasm": "cmp byte ptr [rax], 0",
          "fn": {
            "addr": "0x142af68d0",
            "name": "sub_142AF68D0",
            "size": "0xd2c7"
          }
        },
        {
          "addr": "0x142af9274",
          "disasm": "jz loc_142B02E06",
          "fn": {
            "addr": "0x142af68d0",
            "name": "sub_142AF68D0",
            "size": "0xd2c7"
          }
        },
        {
          "addr": "0x142af927a",
          "disasm": "mov rcx, cs:off_1538E3BF8",
          "fn": {
            "addr": "0x142af68d0",
            "name": "sub_142AF68D0",
            "size": "0xd2c7"
          }
        },
        {
          "addr": "0x142af9281",
          "disasm": "mov rax, [rcx]",
          "fn": {
            "addr": "0x142af68d0",
            "name": "sub_142AF68D0",
            "size": "0xd2c7"
          }
        },
        {
          "addr": "0x142af9284",
          "disasm": "mov rax, [rax+8]",
          "fn": {
            "addr": "0x142af68d0",
            "name": "sub_142AF68D0",
            "size": "0xd2c7"
          }
        },
        {
          "addr": "0x142af9288",
          "disasm": "mov r8, cs:__guard_dispatch_icall_fptr",
          "fn": {
            "addr": "0x142af68d0",
            "name": "sub_142AF68D0",
            "size": "0xd2c7"
          }
        },
        {
          "addr": "0x142af928f",
          "disasm": "mov [rbp+680h+var_388], rdi",
          "fn": {
            "addr": "0x142af68d0",
            "name": "sub_142AF68D0",
            "size": "0xd2c7"
          }
        },
        {
          "addr": "0x142af9296",
          "disasm": "mov edx, 1D8h",
          "fn": {
            "addr": "0x142af68d0",
            "name": "sub_142AF68D0",
            "size": "0xd2c7"
          }
        },
        {
          "addr": "0x142af929b",
          "disasm": "call r8 ; _guard_dispatch_icall_nop",
          "fn": {
            "addr": "0x142af68d0",
            "name": "sub_142AF68D0",
            "size": "0xd2c7"
          }
        },
        {
          "addr": "0x142af929e",
          "disasm": "nop",
          "fn": {
            "addr": "0x142af68d0",
            "name": "sub_142AF68D0",
            "size": "0xd2c7"
          }
        },
        {
          "addr": "0x142af929f",
          "disasm": "mov rbx, rax",
          "fn": {
            "addr": "0x142af68d0",
            "name": "sub_142AF68D0",
            "size": "0xd2c7"
          }
        },
        {
          "addr": "0x142af92a2",
          "disasm": "test rax, rax",
          "fn": {
            "addr": "0x142af68d0",
            "name": "sub_142AF68D0",
            "size": "0xd2c7"
          }
        },
        {
          "addr": "0x142af92a5",
          "disasm": "jz loc_142B038A4",
          "fn": {
            "addr": "0x142af68d0",
            "name": "sub_142AF68D0",
            "size": "0xd2c7"
          }
        },
        {
          "addr": "0x142af92ab",
          "disasm": "pxor xmm0, xmm0",
          "fn": {
            "addr": "0x142af68d0",
            "name": "sub_142AF68D0",
            "size": "0xd2c7"
          }
        },
        {
          "addr": "0x142af92af",
          "disasm": "movdqa xmmword ptr [rbp+680h+SRWLock], xmm0",
          "fn": {
            "addr": "0x142af68d0",
            "name": "sub_142AF68D0",
            "size": "0xd2c7"
          }
        },
        {
          "addr": "0x142af92b7",
          "disasm": "mov qword ptr [rbp+680h+var_110], 0",
          "fn": {
            "addr": "0x142af68d0",
            "name": "sub_142AF68D0",
            "size": "0xd2c7"
          }
        },
        {
          "addr": "0x142af92c2",
          "disasm": "mov rax, [rbp+680h+var_318]",
          "fn": {
            "addr": "0x142af68d0",
            "name": "sub_142AF68D0",
            "size": "0xd2c7"
          }
        },
        {
          "addr": "0x142af92c9",
          "disasm": "mov rax, [rax]",
          "fn": {
            "addr": "0x142af68d0",
            "name": "sub_142AF68D0",
            "size": "0xd2c7"
          }
        },
        {
          "addr": "0x142af92cc",
          "disasm": "test rax, rax",
          "fn": {
            "addr": "0x142af68d0",
            "name": "sub_142AF68D0",
            "size": "0xd2c7"
          }
        },
        {
          "addr": "0x142af92cf",
          "disasm": "jz loc_142B02E06",
          "fn": {
            "addr": "0x142af68d0",
            "name": "sub_142AF68D0",
            "size": "0xd2c7"
          }
        },
        {
          "addr": "0x142af92d5",
          "disasm": "mov [rbp+680h+var_68], rbx",
          "fn": {
            "addr": "0x142af68d0",
            "name": "sub_142AF68D0",
            "size": "0xd2c7"
          }
        },
        {
          "addr": "0x142af92dc",
          "disasm": "mov rcx, [rax+10h]",
          "fn": {
            "addr": "0x142af68d0",
            "name": "sub_142AF68D0",
            "size": "0xd2c7"
          }
        },
        {
          "addr": "0x142af92e0",
          "disasm": "test rcx, rcx",
          "fn": {
            "addr": "0x142af68d0",
            "name": "sub_142AF68D0",
            "size": "0xd2c7"
          }
        },
        {
          "addr": "0x142af92e3",
          "disasm": "jz loc_142AF943A",
          "fn": {
            "addr": "0x142af68d0",
            "name": "sub_142AF68D0",
            "size": "0xd2c7"
          }
        },
        {
          "addr": "0x142af92e9",
          "disasm": "lock inc dword ptr [rcx+8]",
          "fn": {
            "addr": "0x142af68d0",
            "name": "sub_142AF68D0",
            "size": "0xd2c7"
          }
        },
        {
          "addr": "0x142af92ed",
          "disasm": "mov rbx, [rbp+680h+SRWLock+8]",
          "fn": {
            "addr": "0x142af68d0",
            "name": "sub_142AF68D0",
            "size": "0xd2c7"
          }
        },
        {
          "addr": "0x142af92f4",
          "disasm": "movdqu xmm0, xmmword ptr [rax+8]",
          "fn": {
            "addr": "0x142af68d0",
            "name": "sub_142AF68D0",
            "size": "0xd2c7"
          }
        },
        {
          "addr": "0x142af92f9",
          "disasm": "mov rax, [rax+8]",
          "fn": {
            "addr": "0x142af68d0",
            "name": "sub_142AF68D0",
            "size": "0xd2c7"
          }
        },
        {
          "addr": "0x142af92fd",
          "disasm": "movdqa xmmword ptr [rbp+680h+SRWLock], xmm0",
          "fn": {
            "addr": "0x142af68d0",
            "name": "sub_142AF68D0",
            "size": "0xd2c7"
          }
        }
      ],
      "count": 188,
      "cursor": {
        "done": true
      },
      "scanned": 188,
      "truncated": false,
      "next_start": null,
      "error": null
    }
  ]
}
```
