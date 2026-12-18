# Full assembly capture

Database: Windows Client 26.70.i64; session ab1c78d6. AMD64 instructions. Pages follow IDA cursor until done.

```json
{
  "addr": "0x140E16830",
  "pages": [
    {
      "addr": "0x140E16830",
      "asm": {
        "name": "sub_140E16830",
        "start_ea": "0x140e16830",
        "segment": ".text",
        "lines": [
          {
            "addr": "140e16830",
            "instruction": "push rbp",
            "label": "sub_140E16830"
          },
          {
            "addr": "140e16831",
            "instruction": "push r14"
          },
          {
            "addr": "140e16833",
            "instruction": "push rsi"
          },
          {
            "addr": "140e16834",
            "instruction": "push rdi"
          },
          {
            "addr": "140e16835",
            "instruction": "push rbx"
          },
          {
            "addr": "140e16836",
            "instruction": "sub rsp, 1C0h"
          },
          {
            "addr": "140e1683d",
            "instruction": "lea rbp, [rsp+80h]"
          },
          {
            "addr": "140e16845",
            "instruction": "mov [rbp+160h+var_28], 0FFFFFFFFFFFFFFFEh"
          },
          {
            "addr": "140e16850",
            "instruction": "mov rbx, r9"
          },
          {
            "addr": "140e16853",
            "instruction": "mov rdi, r8"
          },
          {
            "addr": "140e16856",
            "instruction": "mov [rbp+160h+var_40], rdx"
          },
          {
            "addr": "140e1685d",
            "instruction": "mov rsi, rcx"
          },
          {
            "addr": "140e16860",
            "instruction": "lea rcx, [rbp+160h+var_100]",
            "label": "loc_140E16860"
          },
          {
            "addr": "140e16864",
            "instruction": "mov rdx, r8"
          },
          {
            "addr": "140e16867",
            "instruction": "call sub_140E07990",
            "refs": [
              {
                "addr": "0x140e07990",
                "name": "sub_140E07990"
              }
            ]
          },
          {
            "addr": "140e1686c",
            "instruction": "nop"
          },
          {
            "addr": "140e1686d",
            "instruction": "lea rcx, [rbp+160h+var_38]",
            "label": "loc_140E1686D"
          },
          {
            "addr": "140e16874",
            "instruction": "xor edx, edx"
          },
          {
            "addr": "140e16876",
            "instruction": "call sub_140001000",
            "refs": [
              {
                "addr": "0x140001000",
                "name": "sub_140001000"
              }
            ]
          },
          {
            "addr": "140e1687b",
            "instruction": "nop"
          },
          {
            "addr": "140e1687c",
            "instruction": "lea rcx, [rbp+160h+var_C8]",
            "label": "loc_140E1687C"
          },
          {
            "addr": "140e16883",
            "instruction": "mov rdx, rbx"
          },
          {
            "addr": "140e16886",
            "instruction": "call sub_140001560",
            "refs": [
              {
                "addr": "0x140001560",
                "name": "sub_140001560"
              }
            ]
          },
          {
            "addr": "140e1688b",
            "instruction": "nop"
          },
          {
            "addr": "140e1688c",
            "instruction": "lea rdx, aSelfsignedid; \"SelfSignedId\"",
            "label": "loc_140E1688C",
            "refs": [
              {
                "addr": "0x15090b8fe",
                "name": "aSelfsignedid",
                "string": "SelfSignedId"
              }
            ]
          },
          {
            "addr": "140e16893",
            "instruction": "lea rcx, [rbp+160h+var_38]"
          },
          {
            "addr": "140e1689a",
            "instruction": "call sub_140002820",
            "refs": [
              {
                "addr": "0x140002820",
                "name": "sub_140002820"
              }
            ]
          },
          {
            "addr": "140e1689f",
            "instruction": "nop"
          },
          {
            "addr": "140e168a0",
            "instruction": "mov rbx, [rbp+160h+arg_20]"
          },
          {
            "addr": "140e168a7",
            "instruction": "lea r14, [rbp+160h+var_C8]"
          },
          {
            "addr": "140e168ae",
            "instruction": "mov rcx, rax"
          },
          {
            "addr": "140e168b1",
            "instruction": "mov rdx, r14"
          },
          {
            "addr": "140e168b4",
            "instruction": "call sub_1400019B0",
            "refs": [
              {
                "addr": "0x1400019b0",
                "name": "sub_1400019B0"
              }
            ]
          },
          {
            "addr": "140e168b9",
            "instruction": "mov rcx, r14"
          },
          {
            "addr": "140e168bc",
            "instruction": "call sub_1400010E0",
            "refs": [
              {
                "addr": "0x1400010e0",
                "name": "sub_1400010E0"
              }
            ]
          },
          {
            "addr": "140e168c1",
            "instruction": "nop"
          },
          {
            "addr": "140e168c2",
            "instruction": "lea rcx, [rbp+160h+var_C8]",
            "label": "loc_140E168C2"
          },
          {
            "addr": "140e168c9",
            "instruction": "mov rdx, rbx"
          },
          {
            "addr": "140e168cc",
            "instruction": "call sub_140001560",
            "refs": [
              {
                "addr": "0x140001560",
                "name": "sub_140001560"
              }
            ]
          },
          {
            "addr": "140e168d1",
            "instruction": "nop"
          },
          {
            "addr": "140e168d2",
            "instruction": "lea rdx, aExternalserver+8; \"ServerAddress\"",
            "label": "loc_140E168D2"
          },
          {
            "addr": "140e168d9",
            "instruction": "lea rcx, [rbp+160h+var_38]"
          },
          {
            "addr": "140e168e0",
            "instruction": "call sub_140002820",
            "refs": [
              {
                "addr": "0x140002820",
                "name": "sub_140002820"
              }
            ]
          },
          {
            "addr": "140e168e5",
            "instruction": "nop"
          },
          {
            "addr": "140e168e6",
            "instruction": "mov rbx, [rbp+160h+arg_28]"
          },
          {
            "addr": "140e168ed",
            "instruction": "mov rcx, rax"
          },
          {
            "addr": "140e168f0",
            "instruction": "mov rdx, r14"
          },
          {
            "addr": "140e168f3",
            "instruction": "call sub_1400019B0",
            "refs": [
              {
                "addr": "0x1400019b0",
                "name": "sub_1400019B0"
              }
            ]
          },
          {
            "addr": "140e168f8",
            "instruction": "mov rcx, r14"
          },
          {
            "addr": "140e168fb",
            "instruction": "call sub_1400010E0",
            "refs": [
              {
                "addr": "0x1400010e0",
                "name": "sub_1400010E0"
              }
            ]
          },
          {
            "addr": "140e16900",
            "instruction": "nop"
          },
          {
            "addr": "140e16901",
            "instruction": "lea rcx, [rbp+160h+var_C8]",
            "label": "loc_140E16901"
          },
          {
            "addr": "140e16908",
            "instruction": "mov rdx, rbx"
          },
          {
            "addr": "140e1690b",
            "instruction": "call sub_1400014C0",
            "refs": [
              {
                "addr": "0x1400014c0",
                "name": "sub_1400014C0"
              }
            ]
          },
          {
            "addr": "140e16910",
            "instruction": "nop"
          },
          {
            "addr": "140e16911",
            "instruction": "lea rdx, aClientrandomid; \"ClientRandomId\"",
            "label": "loc_140E16911",
            "refs": [
              {
                "addr": "0x15090a74d",
                "name": "aClientrandomid",
                "string": "ClientRandomId"
              }
            ]
          },
          {
            "addr": "140e16918",
            "instruction": "lea rcx, [rbp+160h+var_38]"
          },
          {
            "addr": "140e1691f",
            "instruction": "call sub_140002820",
            "refs": [
              {
                "addr": "0x140002820",
                "name": "sub_140002820"
              }
            ]
          },
          {
            "addr": "140e16924",
            "instruction": "nop"
          },
          {
            "addr": "140e16925",
            "instruction": "mov rbx, [rbp+160h+arg_30]"
          },
          {
            "addr": "140e1692c",
            "instruction": "mov rcx, rax"
          },
          {
            "addr": "140e1692f",
            "instruction": "mov rdx, r14"
          },
          {
            "addr": "140e16932",
            "instruction": "call sub_1400019B0",
            "refs": [
              {
                "addr": "0x1400019b0",
                "name": "sub_1400019B0"
              }
            ]
          },
          {
            "addr": "140e16937",
            "instruction": "mov rcx, r14"
          },
          {
            "addr": "140e1693a",
            "instruction": "call sub_1400010E0",
            "refs": [
              {
                "addr": "0x1400010e0",
                "name": "sub_1400010E0"
              }
            ]
          },
          {
            "addr": "140e1693f",
            "instruction": "nop"
          },
          {
            "addr": "140e16940",
            "instruction": "lea rcx, [rbp+160h+var_38]",
            "label": "loc_140E16940"
          },
          {
            "addr": "140e16947",
            "instruction": "mov rdx, rbx"
          },
          {
            "addr": "140e1694a",
            "instruction": "call sub_140E07AC0",
            "refs": [
              {
                "addr": "0x140e07ac0",
                "name": "sub_140E07AC0"
              }
            ]
          },
          {
            "addr": "140e1694f",
            "instruction": "nop"
          },
          {
            "addr": "140e16950",
            "instruction": "cmp [rbp+160h+arg_68], 0"
          },
          {
            "addr": "140e16957",
            "instruction": "jz loc_140E16B91",
            "refs": [
              {
                "addr": "0x140e16b91",
                "name": "loc_140E16B91"
              }
            ]
          },
          {
            "addr": "140e1695d",
            "instruction": "lea rcx, [rbp+160h+var_C8]"
          },
          {
            "addr": "140e16964",
            "instruction": "mov dl, 1"
          },
          {
            "addr": "140e16966",
            "instruction": "call sub_1400015F0",
            "refs": [
              {
                "addr": "0x1400015f0",
                "name": "sub_1400015F0"
              }
            ]
          },
          {
            "addr": "140e1696b",
            "instruction": "nop"
          },
          {
            "addr": "140e1696c",
            "instruction": "lea rdx, aIsedumode; \"IsEduMode\"",
            "label": "loc_140E1696C",
            "refs": [
              {
                "addr": "0x1508e43ab",
                "name": "aIsedumode",
                "string": "IsEduMode"
              }
            ]
          },
          {
            "addr": "140e16973",
            "instruction": "lea rcx, [rbp+160h+var_38]"
          },
          {
            "addr": "140e1697a",
            "instruction": "call sub_140002820",
            "refs": [
              {
                "addr": "0x140002820",
                "name": "sub_140002820"
              }
            ]
          },
          {
            "addr": "140e1697f",
            "instruction": "nop"
          },
          {
            "addr": "140e16980",
            "instruction": "lea rbx, [rbp+160h+var_C8]"
          },
          {
            "addr": "140e16987",
            "instruction": "mov rcx, rax"
          },
          {
            "addr": "140e1698a",
            "instruction": "mov rdx, rbx"
          },
          {
            "addr": "140e1698d",
            "instruction": "call sub_1400019B0",
            "refs": [
              {
                "addr": "0x1400019b0",
                "name": "sub_1400019B0"
              }
            ]
          },
          {
            "addr": "140e16992",
            "instruction": "mov rcx, rbx"
          },
          {
            "addr": "140e16995",
            "instruction": "call sub_1400010E0",
            "refs": [
              {
                "addr": "0x1400010e0",
                "name": "sub_1400010E0"
              }
            ]
          },
          {
            "addr": "140e1699a",
            "instruction": "mov rdx, [rbp+160h+arg_70]"
          },
          {
            "addr": "140e169a1",
            "instruction": "cmp byte ptr [rdx+80h], 1"
          },
          {
            "addr": "140e169a8",
            "instruction": "jnz short loc_140E169DA",
            "refs": [
              {
                "addr": "0x140e169da",
                "name": "loc_140E169DA"
              }
            ]
          },
          {
            "addr": "140e169aa",
            "instruction": "mov rax, [rdx+10h]"
          },
          {
            "addr": "140e169ae",
            "instruction": "cmp qword ptr [rdx+18h], 10h"
          },
          {
            "addr": "140e169b3",
            "instruction": "mov rcx, rdx"
          },
          {
            "addr": "140e169b6",
            "instruction": "jb short loc_140E169BB",
            "refs": [
              {
                "addr": "0x140e169bb",
                "name": "loc_140E169BB"
              }
            ]
          },
          {
            "addr": "140e169b8",
            "instruction": "mov rcx, [rdx]"
          },
          {
            "addr": "140e169bb",
            "instruction": "mov qword ptr [rbp+160h+var_C8], rcx",
            "label": "loc_140E169BB"
          },
          {
            "addr": "140e169c2",
            "instruction": "mov qword ptr [rbp+160h+var_C8+8], rax"
          },
          {
            "addr": "140e169c9",
            "instruction": "mov rax, [rdx+40h]"
          },
          {
            "addr": "140e169cd",
            "instruction": "cmp qword ptr [rdx+48h], 10h"
          },
          {
            "addr": "140e169d2",
            "instruction": "jb short loc_140E169F9",
            "refs": [
              {
                "addr": "0x140e169f9",
                "name": "loc_140E169F9"
              }
            ]
          },
          {
            "addr": "140e169d4",
            "instruction": "mov rcx, [rdx+30h]"
          },
          {
            "addr": "140e169d8",
            "instruction": "jmp short loc_140E169FD",
            "refs": [
              {
                "addr": "0x140e169fd",
                "name": "loc_140E169FD"
              }
            ]
          },
          {
            "addr": "140e169da",
            "instruction": "xorps xmm0, xmm0",
            "label": "loc_140E169DA"
          },
          {
            "addr": "140e169dd",
            "instruction": "movaps [rbp+160h+var_F0], xmm0"
          },
          {
            "addr": "140e169e1",
            "instruction": "mov [rbp+160h+var_E0], 0"
          },
          {
            "addr": "140e169ec",
            "instruction": "mov [rbp+160h+var_D8], 0Fh"
          },
          {
            "addr": "140e169f7",
            "instruction": "jmp short loc_140E16A5F",
            "refs": [
              {
                "addr": "0x140e16a5f",
                "name": "loc_140E16A5F"
              }
            ]
          },
          {
            "addr": "140e169f9",
            "instruction": "lea rcx, [rdx+30h]",
            "label": "loc_140E169F9"
          },
          {
            "addr": "140e169fd",
            "instruction": "mov qword ptr [rbp+160h+var_B8], rcx",
            "label": "loc_140E169FD"
          },
          {
            "addr": "140e16a04",
            "instruction": "mov qword ptr [rbp+160h+var_B8+8], rax"
          },
          {
            "addr": "140e16a0b",
            "instruction": "mov rax, [rdx+70h]"
          },
          {
            "addr": "140e16a0f",
            "instruction": "cmp qword ptr [rdx+78h], 10h"
          },
          {
            "addr": "140e16a14",
            "instruction": "jb short loc_140E16A1C",
            "refs": [
              {
                "addr": "0x140e16a1c",
                "name": "loc_140E16A1C"
              }
            ]
          },
          {
            "addr": "140e16a16",
            "instruction": "mov rcx, [rdx+60h]"
          },
          {
            "addr": "140e16a1a",
            "instruction": "jmp short loc_140E16A20",
            "refs": [
              {
                "addr": "0x140e16a20",
                "name": "loc_140E16A20"
              }
            ]
          },
          {
            "addr": "140e16a1c",
            "instruction": "lea rcx, [rdx+60h]",
            "label": "loc_140E16A1C"
          },
          {
            "addr": "140e16a20",
            "instruction": "mov [rbp+160h+var_A8], rcx",
            "label": "loc_140E16A20"
          },
          {
            "addr": "140e16a27",
            "instruction": "mov [rbp+160h+var_A0], rax"
          },
          {
            "addr": "140e16a2e",
            "instruction": "mov [rbp+160h+var_120], 0DDDh"
          },
          {
            "addr": "140e16a36",
            "instruction": "mov [rbp+160h+var_118], rbx"
          },
          {
            "addr": "140e16a3a",
            "instruction": "lea rax, asc_1507DCA3D+3; \"{}.{}.{}\""
          },
          {
            "addr": "140e16a41",
            "instruction": "mov [rbp+160h+var_110], rax"
          },
          {
            "addr": "140e16a45",
            "instruction": "mov [rbp+160h+var_108], 8"
          },
          {
            "addr": "140e16a4d",
            "instruction": "lea rcx, [rbp+160h+var_F0]; void *",
            "label": "loc_140E16A4D",
            "comments": [
              "void *"
            ]
          },
          {
            "addr": "140e16a51",
            "instruction": "lea rdx, [rbp+160h+var_110]"
          },
          {
            "addr": "140e16a55",
            "instruction": "lea r8, [rbp+160h+var_120]"
          },
          {
            "addr": "140e16a59",
            "instruction": "call sub_140005C70",
            "refs": [
              {
                "addr": "0x140005c70",
                "name": "sub_140005C70"
              }
            ]
          },
          {
            "addr": "140e16a5e",
            "instruction": "nop"
          },
          {
            "addr": "140e16a5f",
            "instruction": "lea rcx, [rbp+160h+var_C8]",
            "label": "loc_140E16A5F"
          },
          {
            "addr": "140e16a66",
            "instruction": "lea rdx, [rbp+160h+var_F0]"
          },
          {
            "addr": "140e16a6a",
            "instruction": "call sub_140001560",
            "refs": [
              {
                "addr": "0x140001560",
                "name": "sub_140001560"
              }
            ]
          },
          {
            "addr": "140e16a6f",
            "instruction": "nop"
          },
          {
            "addr": "140e16a70",
            "instruction": "lea rdx, aEdutokenchain; \"EduTokenChain\"",
            "label": "loc_140E16A70",
            "refs": [
              {
                "addr": "0x1508802cf",
                "name": "aEdutokenchain",
                "string": "EduTokenChain"
              }
            ]
          },
          {
            "addr": "140e16a77",
            "instruction": "lea rcx, [rbp+160h+var_38]"
          },
          {
            "addr": "140e16a7e",
            "instruction": "call sub_140002820",
            "refs": [
              {
                "addr": "0x140002820",
                "name": "sub_140002820"
              }
            ]
          },
          {
            "addr": "140e16a83",
            "instruction": "nop"
          },
          {
            "addr": "140e16a84",
            "instruction": "mov rcx, rax"
          },
          {
            "addr": "140e16a87",
            "instruction": "mov rdx, rbx"
          },
          {
            "addr": "140e16a8a",
            "instruction": "call sub_1400019B0",
            "refs": [
              {
                "addr": "0x1400019b0",
                "name": "sub_1400019B0"
              }
            ]
          },
          {
            "addr": "140e16a8f",
            "instruction": "mov rcx, rbx"
          },
          {
            "addr": "140e16a92",
            "instruction": "call sub_1400010E0",
            "refs": [
              {
                "addr": "0x1400010e0",
                "name": "sub_1400010E0"
              }
            ]
          },
          {
            "addr": "140e16a97",
            "instruction": "mov rax, [rbp+160h+var_D8]"
          },
          {
            "addr": "140e16a9e",
            "instruction": "cmp rax, 10h"
          },
          {
            "addr": "140e16aa2",
            "instruction": "jb short loc_140E16ADA",
            "refs": [
              {
                "addr": "0x140e16ada",
                "name": "loc_140E16ADA"
              }
            ]
          },
          {
            "addr": "140e16aa4",
            "instruction": "mov rcx, qword ptr [rbp+160h+var_F0]"
          },
          {
            "addr": "140e16aa8",
            "instruction": "lea rdx, [rax+1]"
          },
          {
            "addr": "140e16aac",
            "instruction": "cmp rdx, 1000h"
          },
          {
            "addr": "140e16ab3",
            "instruction": "jb short loc_140E16AD4",
            "refs": [
              {
                "addr": "0x140e16ad4",
                "name": "loc_140E16AD4"
              }
            ]
          },
          {
            "addr": "140e16ab5",
            "instruction": "mov r8, [rcx-8]"
          },
          {
            "addr": "140e16ab9",
            "instruction": "add rcx, 0FFFFFFFFFFFFFFF8h"
          },
          {
            "addr": "140e16abd",
            "instruction": "sub rcx, r8"
          },
          {
            "addr": "140e16ac0",
            "instruction": "cmp rcx, 20h ; ' '"
          },
          {
            "addr": "140e16ac4",
            "instruction": "jnb loc_140E17416",
            "refs": [
              {
                "addr": "0x140e17416",
                "name": "loc_140E17416"
              }
            ]
          },
          {
            "addr": "140e16aca",
            "instruction": "add rax, 28h ; '('"
          },
          {
            "addr": "140e16ace",
            "instruction": "mov rdx, rax"
          },
          {
            "addr": "140e16ad1",
            "instruction": "mov rcx, r8"
          },
          {
            "addr": "140e16ad4",
            "instruction": "call sub_1500BAE10",
            "label": "loc_140E16AD4",
            "refs": [
              {
                "addr": "0x1500bae10",
                "name": "sub_1500BAE10"
              }
            ]
          },
          {
            "addr": "140e16ad9",
            "instruction": "nop"
          },
          {
            "addr": "140e16ada",
            "instruction": "lea rcx, [rbp+160h+var_C8]",
            "label": "loc_140E16ADA"
          },
          {
            "addr": "140e16ae1",
            "instruction": "mov rdx, [rbp+160h+arg_78]"
          },
          {
            "addr": "140e16ae8",
            "instruction": "call sub_140001560",
            "refs": [
              {
                "addr": "0x140001560",
                "name": "sub_140001560"
              }
            ]
          },
          {
            "addr": "140e16aed",
            "instruction": "nop"
          },
          {
            "addr": "140e16aee",
            "instruction": "lea rdx, aEdusessiontoke; \"EduSessionToken\"",
            "label": "loc_140E16AEE",
            "refs": [
              {
                "addr": "0x150881db0",
                "name": "aEdusessiontoke",
                "string": "EduSessionToken"
              }
            ]
          },
          {
            "addr": "140e16af5",
            "instruction": "lea rcx, [rbp+160h+var_38]"
          },
          {
            "addr": "140e16afc",
            "instruction": "call sub_140002820",
            "refs": [
              {
                "addr": "0x140002820",
                "name": "sub_140002820"
              }
            ]
          },
          {
            "addr": "140e16b01",
            "instruction": "nop"
          },
          {
            "addr": "140e16b02",
            "instruction": "mov rcx, rax"
          },
          {
            "addr": "140e16b05",
            "instruction": "mov rdx, rbx"
          },
          {
            "addr": "140e16b08",
            "instruction": "call sub_1400019B0",
            "refs": [
              {
                "addr": "0x1400019b0",
                "name": "sub_1400019B0"
              }
            ]
          },
          {
            "addr": "140e16b0d",
            "instruction": "mov rcx, rbx"
          },
          {
            "addr": "140e16b10",
            "instruction": "call sub_1400010E0",
            "refs": [
              {
                "addr": "0x1400010e0",
                "name": "sub_1400010E0"
              }
            ]
          },
          {
            "addr": "140e16b15",
            "instruction": "nop"
          },
          {
            "addr": "140e16b16",
            "instruction": "lea rcx, [rbp+160h+var_C8]",
            "label": "loc_140E16B16"
          },
          {
            "addr": "140e16b1d",
            "instruction": "mov rdx, [rbp+160h+arg_80]"
          },
          {
            "addr": "140e16b24",
            "instruction": "call sub_140001560",
            "refs": [
              {
                "addr": "0x140001560",
                "name": "sub_140001560"
              }
            ]
          },
          {
            "addr": "140e16b29",
            "instruction": "nop"
          },
          {
            "addr": "140e16b2a",
            "instruction": "lea rdx, aEdujoinertohos; \"EduJoinerToHostNonce\"",
            "label": "loc_140E16B2A",
            "refs": [
              {
                "addr": "0x1508e638d",
                "name": "aEdujoinertohos",
                "string": "EduJoinerToHostNonce"
              }
            ]
          },
          {
            "addr": "140e16b31",
            "instruction": "lea rcx, [rbp+160h+var_38]"
          },
          {
            "addr": "140e16b38",
            "instruction": "call sub_140002820",
            "refs": [
              {
                "addr": "0x140002820",
                "name": "sub_140002820"
              }
            ]
          },
          {
            "addr": "140e16b3d",
            "instruction": "nop"
          },
          {
            "addr": "140e16b3e",
            "instruction": "mov r14b, [rbp+160h+arg_88]"
          },
          {
            "addr": "140e16b45",
            "instruction": "mov rcx, rax"
          },
          {
            "addr": "140e16b48",
            "instruction": "mov rdx, rbx"
          },
          {
            "addr": "140e16b4b",
            "instruction": "call sub_1400019B0",
            "refs": [
              {
                "addr": "0x1400019b0",
                "name": "sub_1400019B0"
              }
            ]
          },
          {
            "addr": "140e16b50",
            "instruction": "mov rcx, rbx"
          },
          {
            "addr": "140e16b53",
            "instruction": "call sub_1400010E0",
            "refs": [
              {
                "addr": "0x1400010e0",
                "name": "sub_1400010E0"
              }
            ]
          },
          {
            "addr": "140e16b58",
            "instruction": "movzx edx, r14b"
          },
          {
            "addr": "140e16b5c",
            "instruction": "lea rcx, [rbp+160h+var_C8]",
            "label": "loc_140E16B5C"
          },
          {
            "addr": "140e16b63",
            "instruction": "call sub_1400014B0",
            "refs": [
              {
                "addr": "0x1400014b0",
                "name": "sub_1400014B0"
              }
            ]
          },
          {
            "addr": "140e16b68",
            "instruction": "nop"
          },
          {
            "addr": "140e16b69",
            "instruction": "lea rdx, aAdrole; \"ADRole\"",
            "label": "loc_140E16B69",
            "refs": [
              {
                "addr": "0x1508d47eb",
                "name": "aAdrole",
                "string": "ADRole"
              }
            ]
          },
          {
            "addr": "140e16b70",
            "instruction": "lea rcx, [rbp+160h+var_38]"
          },
          {
            "addr": "140e16b77",
            "instruction": "call sub_140002820",
            "refs": [
              {
                "addr": "0x140002820",
                "name": "sub_140002820"
              }
            ]
          },
          {
            "addr": "140e16b7c",
            "instruction": "nop"
          },
          {
            "addr": "140e16b7d",
            "instruction": "mov rcx, rax"
          },
          {
            "addr": "140e16b80",
            "instruction": "mov rdx, rbx"
          },
          {
            "addr": "140e16b83",
            "instruction": "call sub_1400019B0",
            "refs": [
              {
                "addr": "0x1400019b0",
                "name": "sub_1400019B0"
              }
            ]
          },
          {
            "addr": "140e16b88",
            "instruction": "mov rcx, rbx"
          },
          {
            "addr": "140e16b8b",
            "instruction": "call sub_1400010E0",
            "refs": [
              {
                "addr": "0x1400010e0",
                "name": "sub_1400010E0"
              }
            ]
          },
          {
            "addr": "140e16b90",
            "instruction": "nop"
          },
          {
            "addr": "140e16b91",
            "instruction": "movzx edx, [rbp+160h+arg_58]",
            "label": "loc_140E16B91"
          },
          {
            "addr": "140e16b98",
            "instruction": "lea rcx, [rbp+160h+var_C8]"
          },
          {
            "addr": "140e16b9f",
            "instruction": "call sub_1400015F0",
            "refs": [
              {
                "addr": "0x1400015f0",
                "name": "sub_1400015F0"
              }
            ]
          },
          {
            "addr": "140e16ba4",
            "instruction": "nop"
          },
          {
            "addr": "140e16ba5",
            "instruction": "lea rdx, aClientiseditor; \"ClientIsEditorCapable\"",
            "label": "loc_140E16BA5",
            "refs": [
              {
                "addr": "0x1508d89e2",
                "name": "aClientiseditor",
                "string": "ClientIsEditorCapable"
              }
            ]
          },
          {
            "addr": "140e16bac",
            "instruction": "lea rcx, [rbp+160h+var_38]"
          },
          {
            "addr": "140e16bb3",
            "instruction": "call sub_140002820",
            "refs": [
              {
                "addr": "0x140002820",
                "name": "sub_140002820"
              }
            ]
          },
          {
            "addr": "140e16bb8",
            "instruction": "nop"
          },
          {
            "addr": "140e16bb9",
            "instruction": "mov ebx, [rbp+160h+arg_60]"
          },
          {
            "addr": "140e16bbf",
            "instruction": "lea r14, [rbp+160h+var_C8]"
          },
          {
            "addr": "140e16bc6",
            "instruction": "mov rcx, rax"
          },
          {
            "addr": "140e16bc9",
            "instruction": "mov rdx, r14"
          },
          {
            "addr": "140e16bcc",
            "instruction": "call sub_1400019B0",
            "refs": [
              {
                "addr": "0x1400019b0",
                "name": "sub_1400019B0"
              }
            ]
          },
          {
            "addr": "140e16bd1",
            "instruction": "mov rcx, r14"
          },
          {
            "addr": "140e16bd4",
            "instruction": "call sub_1400010E0",
            "refs": [
              {
                "addr": "0x1400010e0",
                "name": "sub_1400010E0"
              }
            ]
          },
          {
            "addr": "140e16bd9",
            "instruction": "nop"
          },
          {
            "addr": "140e16bda",
            "instruction": "lea rcx, [rbp+160h+var_C8]",
            "label": "loc_140E16BDA"
          },
          {
            "addr": "140e16be1",
            "instruction": "mov edx, ebx"
          },
          {
            "addr": "140e16be3",
            "instruction": "call sub_1400014B0",
            "refs": [
              {
                "addr": "0x1400014b0",
                "name": "sub_1400014B0"
              }
            ]
          },
          {
            "addr": "140e16be8",
            "instruction": "nop"
          },
          {
            "addr": "140e16be9",
            "instruction": "lea rdx, aClienteditorco; \"ClientEditorConnectionIntent\"",
            "label": "loc_140E16BE9",
            "refs": [
              {
                "addr": "0x15080b07a",
                "name": "aClienteditorco",
                "string": "ClientEditorConnectionIntent"
              }
            ]
          },
          {
            "addr": "140e16bf0",
            "instruction": "lea rcx, [rbp+160h+var_38]"
          },
          {
            "addr": "140e16bf7",
            "instruction": "call sub_140002820",
            "refs": [
              {
                "addr": "0x140002820",
                "name": "sub_140002820"
              }
            ]
          },
          {
            "addr": "140e16bfc",
            "instruction": "nop"
          },
          {
            "addr": "140e16bfd",
            "instruction": "lea rbx, [rbp+160h+var_C8]"
          },
          {
            "addr": "140e16c04",
            "instruction": "mov rcx, rax"
          },
          {
            "addr": "140e16c07",
            "instruction": "mov rdx, rbx"
          },
          {
            "addr": "140e16c0a",
            "instruction": "call sub_1400019B0",
            "refs": [
              {
                "addr": "0x1400019b0",
                "name": "sub_1400019B0"
              }
            ]
          },
          {
            "addr": "140e16c0f",
            "instruction": "mov rcx, rbx"
          },
          {
            "addr": "140e16c12",
            "instruction": "call sub_1400010E0",
            "refs": [
              {
                "addr": "0x1400010e0",
                "name": "sub_1400010E0"
              }
            ]
          },
          {
            "addr": "140e16c17",
            "instruction": "mov eax, cs:dword_1539AC750",
            "refs": [
              {
                "addr": "0x1539ac750",
                "name": "dword_1539AC750"
              }
            ]
          },
          {
            "addr": "140e16c1d",
            "instruction": "mov ecx, cs:TlsIndex",
            "refs": [
              {
                "addr": "0x153910ee8",
                "name": "TlsIndex"
              }
            ]
          },
          {
            "addr": "140e16c23",
            "instruction": "mov rdx, gs:58h"
          },
          {
            "addr": "140e16c2c",
            "instruction": "mov rcx, [rdx+rcx*8]"
          },
          {
            "addr": "140e16c30",
            "instruction": "cmp eax, [rcx+4]"
          },
          {
            "addr": "140e16c36",
            "instruction": "jg loc_140E173D3",
            "refs": [
              {
                "addr": "0x140e173d3",
                "name": "loc_140E173D3"
              }
            ]
          },
          {
            "addr": "140e16c3c",
            "instruction": "lea rdx, qword_1539AC518",
            "label": "loc_140E16C3C",
            "refs": [
              {
                "addr": "0x1539ac518",
                "name": "qword_1539AC518"
              }
            ]
          },
          {
            "addr": "140e16c43",
            "instruction": "lea rcx, [rbp+160h+var_C8]"
          },
          {
            "addr": "140e16c4a",
            "instruction": "call sub_140001560",
            "refs": [
              {
                "addr": "0x140001560",
                "name": "sub_140001560"
              }
            ]
          },
          {
            "addr": "140e16c4f",
            "instruction": "nop"
          },
          {
            "addr": "140e16c50",
            "instruction": "lea rdx, aGameversion; \"GameVersion\"",
            "label": "loc_140E16C50",
            "refs": [
              {
                "addr": "0x15087cae3",
                "name": "aGameversion",
                "string": "GameVersion"
              }
            ]
          },
          {
            "addr": "140e16c57",
            "instruction": "lea rcx, [rbp+160h+var_38]"
          },
          {
            "addr": "140e16c5e",
            "instruction": "call sub_140002820",
            "refs": [
              {
                "addr": "0x140002820",
                "name": "sub_140002820"
              }
            ]
          },
          {
            "addr": "140e16c63",
            "instruction": "nop"
          },
          {
            "addr": "140e16c64",
            "instruction": "mov rcx, rax"
          },
          {
            "addr": "140e16c67",
            "instruction": "mov rdx, rbx"
          },
          {
            "addr": "140e16c6a",
            "instruction": "call sub_1400019B0",
            "refs": [
              {
                "addr": "0x1400019b0",
                "name": "sub_1400019B0"
              }
            ]
          },
          {
            "addr": "140e16c6f",
            "instruction": "mov rcx, rbx"
          },
          {
            "addr": "140e16c72",
            "instruction": "call sub_1400010E0",
            "refs": [
              {
                "addr": "0x1400010e0",
                "name": "sub_1400010E0"
              }
            ]
          },
          {
            "addr": "140e16c77",
            "instruction": "mov rax, [rbp+160h+var_40]"
          },
          {
            "addr": "140e16c7e",
            "instruction": "mov rax, [rax]"
          },
          {
            "addr": "140e16c81",
            "instruction": "lea rdx, String",
            "refs": [
              {
                "addr": "0x1503087c0",
                "name": "String"
              }
            ]
          },
          {
            "addr": "140e16c88",
            "instruction": "test rax, rax"
          },
          {
            "addr": "140e16c8b",
            "instruction": "jz short loc_140E16CCC",
            "refs": [
              {
                "addr": "0x140e16ccc",
                "name": "loc_140E16CCC"
              }
            ]
          },
          {
            "addr": "140e16c8d",
            "instruction": "cmp byte ptr [rax], 1"
          },
          {
            "addr": "140e16c90",
            "instruction": "jnz short loc_140E16CCC",
            "refs": [
              {
                "addr": "0x140e16ccc",
                "name": "loc_140E16CCC"
              }
            ]
          },
          {
            "addr": "140e16c92",
            "instruction": "mov rax, [rbp+160h+var_40]"
          },
          {
            "addr": "140e16c99",
            "instruction": "mov rbx, [rax+10h]"
          },
          {
            "addr": "140e16c9d",
            "instruction": "mov rax, [rbx]"
          },
          {
            "addr": "140e16ca0",
            "instruction": "mov rax, [rax+0AC0h]"
          },
          {
            "addr": "140e16ca7",
            "instruction": "mov rcx, rbx",
            "label": "loc_140E16CA7"
          },
          {
            "addr": "140e16caa",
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
            "addr": "140e16cb0",
            "instruction": "nop"
          },
          {
            "addr": "140e16cb1",
            "instruction": "mov ecx, 328h"
          },
          {
            "addr": "140e16cb6",
            "instruction": "add rcx, [rbx+20h]"
          },
          {
            "addr": "140e16cba",
            "instruction": "lea rdx, [rax+8]"
          },
          {
            "addr": "140e16cbe",
            "instruction": "test rax, rax"
          },
          {
            "addr": "140e16cc1",
            "instruction": "cmovz rdx, rcx"
          },
          {
            "addr": "140e16cc5",
            "instruction": "mov rdx, [rdx]"
          },
          {
            "addr": "140e16cc8",
            "instruction": "add rdx, 8"
          },
          {
            "addr": "140e16ccc",
            "instruction": "lea rcx, [rbp+160h+var_C8]",
            "label": "loc_140E16CCC"
          },
          {
            "addr": "140e16cd3",
            "instruction": "call sub_140001560",
            "refs": [
              {
                "addr": "0x140001560",
                "name": "sub_140001560"
              }
            ]
          },
          {
            "addr": "140e16cd8",
            "instruction": "nop"
          },
          {
            "addr": "140e16cd9",
            "instruction": "lea rdx, aDevicemodel; \"DeviceModel\"",
            "label": "loc_140E16CD9",
            "refs": [
              {
                "addr": "0x150892dea",
                "name": "aDevicemodel",
                "string": "DeviceModel"
              }
            ]
          },
          {
            "addr": "140e16ce0",
            "instruction": "lea rcx, [rbp+160h+var_38]"
          },
          {
            "addr": "140e16ce7",
            "instruction": "call sub_140002820",
            "refs": [
              {
                "addr": "0x140002820",
                "name": "sub_140002820"
              }
            ]
          },
          {
            "addr": "140e16cec",
            "instruction": "nop"
          },
          {
            "addr": "140e16ced",
            "instruction": "lea rbx, [rbp+160h+var_C8]"
          },
          {
            "addr": "140e16cf4",
            "instruction": "mov rcx, rax"
          },
          {
            "addr": "140e16cf7",
            "instruction": "mov rdx, rbx"
          },
          {
            "addr": "140e16cfa",
            "instruction": "call sub_1400019B0",
            "refs": [
              {
                "addr": "0x1400019b0",
                "name": "sub_1400019B0"
              }
            ]
          },
          {
            "addr": "140e16cff",
            "instruction": "mov rcx, rbx"
          },
          {
            "addr": "140e16d02",
            "instruction": "call sub_1400010E0",
            "refs": [
              {
                "addr": "0x1400010e0",
                "name": "sub_1400010E0"
              }
            ]
          },
          {
            "addr": "140e16d07",
            "instruction": "mov rax, [rbp+160h+var_40]"
          },
          {
            "addr": "140e16d0e",
            "instruction": "mov rax, [rax]"
          },
          {
            "addr": "140e16d11",
            "instruction": "mov edx, 0FFFFFFFFh"
          },
          {
            "addr": "140e16d16",
            "instruction": "test rax, rax"
          },
          {
            "addr": "140e16d19",
            "instruction": "jz short loc_140E16D3E",
            "refs": [
              {
                "addr": "0x140e16d3e",
                "name": "loc_140E16D3E"
              }
            ]
          },
          {
            "addr": "140e16d1b",
            "instruction": "cmp byte ptr [rax], 1"
          },
          {
            "addr": "140e16d1e",
            "instruction": "jnz short loc_140E16D3E",
            "refs": [
              {
                "addr": "0x140e16d3e",
                "name": "loc_140E16D3E"
              }
            ]
          },
          {
            "addr": "140e16d20",
            "instruction": "mov rax, [rbp+160h+var_40]"
          },
          {
            "addr": "140e16d27",
            "instruction": "mov rcx, [rax+10h]"
          },
          {
            "addr": "140e16d2b",
            "instruction": "mov rax, [rcx]"
          },
          {
            "addr": "140e16d2e",
            "instruction": "mov rax, [rax+0A0h]"
          },
          {
            "addr": "140e16d35",
            "instruction": "call cs:__guard_dispatch_icall_fptr",
            "label": "loc_140E16D35",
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
            "addr": "140e16d3b",
            "instruction": "nop"
          },
          {
            "addr": "140e16d3c",
            "instruction": "mov edx, eax"
          },
          {
            "addr": "140e16d3e",
            "instruction": "lea rcx, [rbp+160h+var_C8]",
            "label": "loc_140E16D3E"
          },
          {
            "addr": "140e16d45",
            "instruction": "call sub_1400014B0",
            "refs": [
              {
                "addr": "0x1400014b0",
                "name": "sub_1400014B0"
              }
            ]
          },
          {
            "addr": "140e16d4a",
            "instruction": "nop"
          },
          {
            "addr": "140e16d4b",
            "instruction": "lea rdx, aDeviceos; \"DeviceOS\"",
            "label": "loc_140E16D4B",
            "refs": [
              {
                "addr": "0x150b18ce4",
                "name": "aDeviceos",
                "string": "DeviceOS"
              }
            ]
          },
          {
            "addr": "140e16d52",
            "instruction": "lea rcx, [rbp+160h+var_38]"
          },
          {
            "addr": "140e16d59",
            "instruction": "call sub_140002820",
            "refs": [
              {
                "addr": "0x140002820",
                "name": "sub_140002820"
              }
            ]
          },
          {
            "addr": "140e16d5e",
            "instruction": "nop"
          },
          {
            "addr": "140e16d5f",
            "instruction": "mov rcx, rax"
          },
          {
            "addr": "140e16d62",
            "instruction": "mov rdx, rbx"
          },
          {
            "addr": "140e16d65",
            "instruction": "call sub_1400019B0",
            "refs": [
              {
                "addr": "0x1400019b0",
                "name": "sub_1400019B0"
              }
            ]
          },
          {
            "addr": "140e16d6a",
            "instruction": "mov rcx, rbx"
          },
          {
            "addr": "140e16d6d",
            "instruction": "call sub_1400010E0",
            "refs": [
              {
                "addr": "0x1400010e0",
                "name": "sub_1400010E0"
              }
            ]
          },
          {
            "addr": "140e16d72",
            "instruction": "mov rax, [rbp+160h+var_40]"
          },
          {
            "addr": "140e16d79",
            "instruction": "mov rax, [rax]"
          },
          {
            "addr": "140e16d7c",
            "instruction": "xor edx, edx"
          },
          {
            "addr": "140e16d7e",
            "instruction": "test rax, rax"
          },
          {
            "addr": "140e16d81",
            "instruction": "jz short loc_140E16DA6",
            "refs": [
              {
                "addr": "0x140e16da6",
                "name": "loc_140E16DA6"
              }
            ]
          },
          {
            "addr": "140e16d83",
            "instruction": "cmp byte ptr [rax], 1"
          },
          {
            "addr": "140e16d86",
            "instruction": "jnz short loc_140E16DA6",
            "refs": [
              {
                "addr": "0x140e16da6",
                "name": "loc_140E16DA6"
              }
            ]
          },
          {
            "addr": "140e16d88",
            "instruction": "mov rax, [rbp+160h+var_40]"
          },
          {
            "addr": "140e16d8f",
            "instruction": "mov rcx, [rax+10h]"
          },
          {
            "addr": "140e16d93",
            "instruction": "mov rax, [rcx]"
          },
          {
            "addr": "140e16d96",
            "instruction": "mov rax, [rax+888h]"
          },
          {
            "addr": "140e16d9d",
            "instruction": "call cs:__guard_dispatch_icall_fptr",
            "label": "loc_140E16D9D",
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
            "addr": "140e16da3",
            "instruction": "nop"
          },
          {
            "addr": "140e16da4",
            "instruction": "mov edx, eax"
          },
          {
            "addr": "140e16da6",
            "instruction": "lea rcx, [rbp+160h+var_C8]",
            "label": "loc_140E16DA6"
          },
          {
            "addr": "140e16dad",
            "instruction": "call sub_1400014B0",
            "refs": [
              {
                "addr": "0x1400014b0",
                "name": "sub_1400014B0"
              }
            ]
          },
          {
            "addr": "140e16db2",
            "instruction": "nop"
          },
          {
            "addr": "140e16db3",
            "instruction": "lea rdx, aDefaultinputmo; \"DefaultInputMode\"",
            "label": "loc_140E16DB3",
            "refs": [
              {
                "addr": "0x1508e43c6",
                "name": "aDefaultinputmo",
                "string": "DefaultInputMode"
              }
            ]
          },
          {
            "addr": "140e16dba",
            "instruction": "lea rcx, [rbp+160h+var_38]"
          },
          {
            "addr": "140e16dc1",
            "instruction": "call sub_140002820",
            "refs": [
              {
                "addr": "0x140002820",
                "name": "sub_140002820"
              }
            ]
          },
          {
            "addr": "140e16dc6",
            "instruction": "nop"
          },
          {
            "addr": "140e16dc7",
            "instruction": "mov ebx, [rbp+160h+arg_40]"
          },
          {
            "addr": "140e16dcd",
            "instruction": "mov rcx, rax"
          },
          {
            "addr": "140e16dd0",
            "instruction": "mov rdx, r14"
          },
          {
            "addr": "140e16dd3",
            "instruction": "call sub_1400019B0",
            "refs": [
              {
                "addr": "0x1400019b0",
                "name": "sub_1400019B0"
              }
            ]
          },
          {
            "addr": "140e16dd8",
            "instruction": "mov rcx, r14"
          },
          {
            "addr": "140e16ddb",
            "instruction": "call sub_1400010E0",
            "refs": [
              {
                "addr": "0x1400010e0",
                "name": "sub_1400010E0"
              }
            ]
          },
          {
            "addr": "140e16de0",
            "instruction": "nop"
          },
          {
            "addr": "140e16de1",
            "instruction": "lea rcx, [rbp+160h+var_C8]",
            "label": "loc_140E16DE1"
          },
          {
            "addr": "140e16de8",
            "instruction": "mov edx, ebx"
          },
          {
            "addr": "140e16dea",
            "instruction": "call sub_1400014B0",
            "refs": [
              {
                "addr": "0x1400014b0",
                "name": "sub_1400014B0"
              }
            ]
          },
          {
            "addr": "140e16def",
            "instruction": "nop"
          },
          {
            "addr": "140e16df0",
            "instruction": "lea rdx, xmmword_1508E43B5",
            "label": "loc_140E16DF0",
            "refs": [
              {
                "addr": "0x1508e43b5",
                "name": "xmmword_1508E43B5"
              }
            ]
          },
          {
            "addr": "140e16df7",
            "instruction": "lea rcx, [rbp+160h+var_38]"
          },
          {
            "addr": "140e16dfe",
            "instruction": "call sub_140002820",
            "refs": [
              {
                "addr": "0x140002820",
                "name": "sub_140002820"
              }
            ]
          },
          {
            "addr": "140e16e03",
            "instruction": "nop"
          },
          {
            "addr": "140e16e04",
            "instruction": "mov ebx, [rbp+160h+arg_48]"
          },
          {
            "addr": "140e16e0a",
            "instruction": "mov rcx, rax"
          },
          {
            "addr": "140e16e0d",
            "instruction": "mov rdx, r14"
          },
          {
            "addr": "140e16e10",
            "instruction": "call sub_1400019B0",
            "refs": [
              {
                "addr": "0x1400019b0",
                "name": "sub_1400019B0"
              }
            ]
          },
          {
            "addr": "140e16e15",
            "instruction": "mov rcx, r14"
          },
          {
            "addr": "140e16e18",
            "instruction": "call sub_1400010E0",
            "refs": [
              {
                "addr": "0x1400010e0",
                "name": "sub_1400010E0"
              }
            ]
          },
          {
            "addr": "140e16e1d",
            "instruction": "nop"
          },
          {
            "addr": "140e16e1e",
            "instruction": "lea rcx, [rbp+160h+var_C8]",
            "label": "loc_140E16E1E"
          },
          {
            "addr": "140e16e25",
            "instruction": "mov edx, ebx"
          },
          {
            "addr": "140e16e27",
            "instruction": "call sub_1400014B0",
            "refs": [
              {
                "addr": "0x1400014b0",
                "name": "sub_1400014B0"
              }
            ]
          },
          {
            "addr": "140e16e2c",
            "instruction": "nop"
          },
          {
            "addr": "140e16e2d",
            "instruction": "lea rdx, aGuiscale; \"GuiScale\"",
            "label": "loc_140E16E2D",
            "refs": [
              {
                "addr": "0x1508da3d1",
                "name": "aGuiscale",
                "string": "GuiScale"
              }
            ]
          },
          {
            "addr": "140e16e34",
            "instruction": "lea rcx, [rbp+160h+var_38]"
          },
          {
            "addr": "140e16e3b",
            "instruction": "call sub_140002820",
            "refs": [
              {
                "addr": "0x140002820",
                "name": "sub_140002820"
              }
            ]
          },
          {
            "addr": "140e16e40",
            "instruction": "nop"
          },
          {
            "addr": "140e16e41",
            "instruction": "mov rbx, [rbp+160h+arg_50]"
          },
          {
            "addr": "140e16e48",
            "instruction": "mov rcx, rax"
          },
          {
            "addr": "140e16e4b",
            "instruction": "mov rdx, r14"
          },
          {
            "addr": "140e16e4e",
            "instruction": "call sub_1400019B0",
            "refs": [
              {
                "addr": "0x1400019b0",
                "name": "sub_1400019B0"
              }
            ]
          },
          {
            "addr": "140e16e53",
            "instruction": "mov rcx, r14"
          },
          {
            "addr": "140e16e56",
            "instruction": "call sub_1400010E0",
            "refs": [
              {
                "addr": "0x1400010e0",
                "name": "sub_1400010E0"
              }
            ]
          },
          {
            "addr": "140e16e5b",
            "instruction": "nop"
          },
          {
            "addr": "140e16e5c",
            "instruction": "lea rcx, [rbp+160h+var_C8]",
            "label": "loc_140E16E5C"
          },
          {
            "addr": "140e16e63",
            "instruction": "mov rdx, rbx"
          },
          {
            "addr": "140e16e66",
            "instruction": "call sub_140001560",
            "refs": [
              {
                "addr": "0x140001560",
                "name": "sub_140001560"
              }
            ]
          },
          {
            "addr": "140e16e6b",
            "instruction": "nop"
          },
          {
            "addr": "140e16e6c",
            "instruction": "lea rdx, aLanguagecode; \"LanguageCode\"",
            "label": "loc_140E16E6C",
            "refs": [
              {
                "addr": "0x1508e4e29",
                "name": "aLanguagecode",
                "string": "LanguageCode"
              }
            ]
          },
          {
            "addr": "140e16e73",
            "instruction": "lea rcx, [rbp+160h+var_38]"
          },
          {
            "addr": "140e16e7a",
            "instruction": "call sub_140002820",
            "refs": [
              {
                "addr": "0x140002820",
                "name": "sub_140002820"
              }
            ]
          },
          {
            "addr": "140e16e7f",
            "instruction": "nop"
          },
          {
            "addr": "140e16e80",
            "instruction": "mov rbx, [rbp+160h+arg_90]"
          },
          {
            "addr": "140e16e87",
            "instruction": "mov rcx, rax"
          },
          {
            "addr": "140e16e8a",
            "instruction": "mov rdx, r14"
          },
          {
            "addr": "140e16e8d",
            "instruction": "call sub_1400019B0",
            "refs": [
              {
                "addr": "0x1400019b0",
                "name": "sub_1400019B0"
              }
            ]
          },
          {
            "addr": "140e16e92",
            "instruction": "mov rcx, r14"
          },
          {
            "addr": "140e16e95",
            "instruction": "call sub_1400010E0",
            "refs": [
              {
                "addr": "0x1400010e0",
                "name": "sub_1400010E0"
              }
            ]
          },
          {
            "addr": "140e16e9a",
            "instruction": "cmp qword ptr [rbx+10h], 0"
          },
          {
            "addr": "140e16e9f",
            "instruction": "jz short loc_140E16EE0",
            "refs": [
              {
                "addr": "0x140e16ee0",
                "name": "loc_140E16EE0"
              }
            ]
          },
          {
            "addr": "140e16ea1",
            "instruction": "lea rcx, [rbp+160h+var_C8]",
            "label": "loc_140E16EA1"
          },
          {
            "addr": "140e16ea8",
            "instruction": "mov rdx, rbx"
          },
          {
            "addr": "140e16eab",
            "instruction": "call sub_140001560",
            "refs": [
              {
                "addr": "0x140001560",
                "name": "sub_140001560"
              }
            ]
          },
          {
            "addr": "140e16eb0",
            "instruction": "nop"
          },
          {
            "addr": "140e16eb1",
            "instruction": "lea rdx, aPlatformuserid; \"PlatformUserId\"",
            "label": "loc_140E16EB1",
            "refs": [
              {
                "addr": "0x15090a0ea",
                "name": "aPlatformuserid",
                "string": "PlatformUserId"
              }
            ]
          },
          {
            "addr": "140e16eb8",
            "instruction": "lea rcx, [rbp+160h+var_38]"
          },
          {
            "addr": "140e16ebf",
            "instruction": "call sub_140002820",
            "refs": [
              {
                "addr": "0x140002820",
                "name": "sub_140002820"
              }
            ]
          },
          {
            "addr": "140e16ec4",
            "instruction": "nop"
          },
          {
            "addr": "140e16ec5",
            "instruction": "lea rbx, [rbp+160h+var_C8]"
          },
          {
            "addr": "140e16ecc",
            "instruction": "mov rcx, rax"
          },
          {
            "addr": "140e16ecf",
            "instruction": "mov rdx, rbx"
          },
          {
            "addr": "140e16ed2",
            "instruction": "call sub_1400019B0",
            "refs": [
              {
                "addr": "0x1400019b0",
                "name": "sub_1400019B0"
              }
            ]
          },
          {
            "addr": "140e16ed7",
            "instruction": "mov rcx, rbx"
          },
          {
            "addr": "140e16eda",
            "instruction": "call sub_1400010E0",
            "refs": [
              {
                "addr": "0x1400010e0",
                "name": "sub_1400010E0"
              }
            ]
          },
          {
            "addr": "140e16edf",
            "instruction": "nop"
          },
          {
            "addr": "140e16ee0",
            "instruction": "mov rdx, [rbp+160h+arg_98]",
            "label": "loc_140E16EE0"
          },
          {
            "addr": "140e16ee7",
            "instruction": "lea rcx, [rbp+160h+var_C8]"
          },
          {
            "addr": "140e16eee",
            "instruction": "call sub_140001560",
            "refs": [
              {
                "addr": "0x140001560",
                "name": "sub_140001560"
              }
            ]
          },
          {
            "addr": "140e16ef3",
            "instruction": "nop"
          },
          {
            "addr": "140e16ef4",
            "instruction": "lea rdx, aThirdpartyname; \"ThirdPartyName\"",
            "label": "loc_140E16EF4",
            "refs": [
              {
                "addr": "0x1508cf658",
                "name": "aThirdpartyname",
                "string": "ThirdPartyName"
              }
            ]
          },
          {
            "addr": "140e16efb",
            "instruction": "lea rcx, [rbp+160h+var_38]"
          },
          {
            "addr": "140e16f02",
            "instruction": "call sub_140002820",
            "refs": [
              {
                "addr": "0x140002820",
                "name": "sub_140002820"
              }
            ]
          },
          {
            "addr": "140e16f07",
            "instruction": "nop"
          },
          {
            "addr": "140e16f08",
            "instruction": "mov rbx, [rbp+160h+arg_A0]"
          },
          {
            "addr": "140e16f0f",
            "instruction": "mov rcx, rax"
          },
          {
            "addr": "140e16f12",
            "instruction": "mov rdx, r14"
          },
          {
            "addr": "140e16f15",
            "instruction": "call sub_1400019B0",
            "refs": [
              {
                "addr": "0x1400019b0",
                "name": "sub_1400019B0"
              }
            ]
          },
          {
            "addr": "140e16f1a",
            "instruction": "mov rcx, r14"
          },
          {
            "addr": "140e16f1d",
            "instruction": "call sub_1400010E0",
            "refs": [
              {
                "addr": "0x1400010e0",
                "name": "sub_1400010E0"
              }
            ]
          },
          {
            "addr": "140e16f22",
            "instruction": "nop"
          },
          {
            "addr": "140e16f23",
            "instruction": "lea rcx, [rbp+160h+var_C8]",
            "label": "loc_140E16F23"
          },
          {
            "addr": "140e16f2a",
            "instruction": "mov rdx, rbx"
          },
          {
            "addr": "140e16f2d",
            "instruction": "call sub_140001560",
            "refs": [
              {
                "addr": "0x140001560",
                "name": "sub_140001560"
              }
            ]
          },
          {
            "addr": "140e16f32",
            "instruction": "nop"
          },
          {
            "addr": "140e16f33",
            "instruction": "lea rdx, xmmword_15090B57C",
            "label": "loc_140E16F33",
            "refs": [
              {
                "addr": "0x15090b57c",
                "name": "xmmword_15090B57C"
              }
            ]
          },
          {
            "addr": "140e16f3a",
            "instruction": "lea rcx, [rbp+160h+var_38]"
          },
          {
            "addr": "140e16f41",
            "instruction": "call sub_140002820",
            "refs": [
              {
                "addr": "0x140002820",
                "name": "sub_140002820"
              }
            ]
          },
          {
            "addr": "140e16f46",
            "instruction": "nop"
          },
          {
            "addr": "140e16f47",
            "instruction": "mov rbx, [rbp+160h+arg_A8]"
          },
          {
            "addr": "140e16f4e",
            "instruction": "mov rcx, rax"
          },
          {
            "addr": "140e16f51",
            "instruction": "mov rdx, r14"
          },
          {
            "addr": "140e16f54",
            "instruction": "call sub_1400019B0",
            "refs": [
              {
                "addr": "0x1400019b0",
                "name": "sub_1400019B0"
              }
            ]
          },
          {
            "addr": "140e16f59",
            "instruction": "mov rcx, r14"
          },
          {
            "addr": "140e16f5c",
            "instruction": "call sub_1400010E0",
            "refs": [
              {
                "addr": "0x1400010e0",
                "name": "sub_1400010E0"
              }
            ]
          },
          {
            "addr": "140e16f61",
            "instruction": "nop"
          },
          {
            "addr": "140e16f62",
            "instruction": "lea rcx, [rbp+160h+var_C8]",
            "label": "loc_140E16F62"
          },
          {
            "addr": "140e16f69",
            "instruction": "mov rdx, rbx"
          },
          {
            "addr": "140e16f6c",
            "instruction": "call sub_140001560",
            "refs": [
              {
                "addr": "0x140001560",
                "name": "sub_140001560"
              }
            ]
          },
          {
            "addr": "140e16f71",
            "instruction": "nop"
          },
          {
            "addr": "140e16f72",
            "instruction": "lea rdx, xmmword_15090B58D",
            "label": "loc_140E16F72",
            "refs": [
              {
                "addr": "0x15090b58d",
                "name": "xmmword_15090B58D"
              }
            ]
          },
          {
            "addr": "140e16f79",
            "instruction": "lea rcx, [rbp+160h+var_38]"
          },
          {
            "addr": "140e16f80",
            "instruction": "call sub_140002820",
            "refs": [
              {
                "addr": "0x140002820",
                "name": "sub_140002820"
              }
            ]
          },
          {
            "addr": "140e16f85",
            "instruction": "nop"
          },
          {
            "addr": "140e16f86",
            "instruction": "lea rbx, [rbp+160h+var_C8]"
          },
          {
            "addr": "140e16f8d",
            "instruction": "mov rcx, rax"
          },
          {
            "addr": "140e16f90",
            "instruction": "mov rdx, rbx"
          },
          {
            "addr": "140e16f93",
            "instruction": "call sub_1400019B0",
            "refs": [
              {
                "addr": "0x1400019b0",
                "name": "sub_1400019B0"
              }
            ]
          },
          {
            "addr": "140e16f98",
            "instruction": "mov rcx, rbx"
          },
          {
            "addr": "140e16f9b",
            "instruction": "call sub_1400010E0",
            "refs": [
              {
                "addr": "0x1400010e0",
                "name": "sub_1400010E0"
              }
            ]
          },
          {
            "addr": "140e16fa0",
            "instruction": "mov rax, [rbp+160h+var_40]"
          },
          {
            "addr": "140e16fa7",
            "instruction": "mov rax, [rax]"
          },
          {
            "addr": "140e16faa",
            "instruction": "xor edx, edx"
          },
          {
            "addr": "140e16fac",
            "instruction": "test rax, rax"
          },
          {
            "addr": "140e16faf",
            "instruction": "jz short loc_140E16FD4",
            "refs": [
              {
                "addr": "0x140e16fd4",
                "name": "loc_140E16FD4"
              }
            ]
          },
          {
            "addr": "140e16fb1",
            "instruction": "cmp byte ptr [rax], 1"
          },
          {
            "addr": "140e16fb4",
            "instruction": "jnz short loc_140E16FD4",
            "refs": [
              {
                "addr": "0x140e16fd4",
                "name": "loc_140E16FD4"
              }
            ]
          },
          {
            "addr": "140e16fb6",
            "instruction": "mov rax, [rbp+160h+var_40]"
          },
          {
            "addr": "140e16fbd",
            "instruction": "mov rcx, [rax+10h]"
          },
          {
            "addr": "140e16fc1",
            "instruction": "mov rax, [rcx]"
          },
          {
            "addr": "140e16fc4",
            "instruction": "mov rax, [rax+6E0h]"
          },
          {
            "addr": "140e16fcb",
            "instruction": "call cs:__guard_dispatch_icall_fptr",
            "label": "loc_140E16FCB",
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
            "addr": "140e16fd1",
            "instruction": "nop"
          },
          {
            "addr": "140e16fd2",
            "instruction": "mov edx, eax"
          },
          {
            "addr": "140e16fd4",
            "instruction": "lea rcx, [rbp+160h+var_C8]",
            "label": "loc_140E16FD4"
          },
          {
            "addr": "140e16fdb",
            "instruction": "call sub_1400014B0",
            "refs": [
              {
                "addr": "0x1400014b0",
                "name": "sub_1400014B0"
              }
            ]
          },
          {
            "addr": "140e16fe0",
            "instruction": "nop"
          },
          {
            "addr": "140e16fe1",
            "instruction": "lea rdx, aPlatformtype; \"PlatformType\"",
            "label": "loc_140E16FE1",
            "refs": [
              {
                "addr": "0x1508c5761",
                "name": "aPlatformtype",
                "string": "PlatformType"
              }
            ]
          },
          {
            "addr": "140e16fe8",
            "instruction": "lea rcx, [rbp+160h+var_38]"
          },
          {
            "addr": "140e16fef",
            "instruction": "call sub_140002820",
            "refs": [
              {
                "addr": "0x140002820",
                "name": "sub_140002820"
              }
            ]
          },
          {
            "addr": "140e16ff4",
            "instruction": "nop"
          },
          {
            "addr": "140e16ff5",
            "instruction": "mov rbx, [rbp+160h+arg_38]"
          },
          {
            "addr": "140e16ffc",
            "instruction": "mov rcx, rax"
          },
          {
            "addr": "140e16fff",
            "instruction": "mov rdx, r14"
          },
          {
            "addr": "140e17002",
            "instruction": "call sub_1400019B0",
            "refs": [
              {
                "addr": "0x1400019b0",
                "name": "sub_1400019B0"
              }
            ]
          },
          {
            "addr": "140e17007",
            "instruction": "mov rcx, r14"
          },
          {
            "addr": "140e1700a",
            "instruction": "call sub_1400010E0",
            "refs": [
              {
                "addr": "0x1400010e0",
                "name": "sub_1400010E0"
              }
            ]
          },
          {
            "addr": "140e1700f",
            "instruction": "nop"
          },
          {
            "addr": "140e17010",
            "instruction": "lea rcx, [rbp+160h+var_C8]",
            "label": "loc_140E17010"
          },
          {
            "addr": "140e17017",
            "instruction": "mov rdx, rbx"
          },
          {
            "addr": "140e1701a",
            "instruction": "call sub_140001560",
            "refs": [
              {
                "addr": "0x140001560",
                "name": "sub_140001560"
              }
            ]
          },
          {
            "addr": "140e1701f",
            "instruction": "nop"
          },
          {
            "addr": "140e17020",
            "instruction": "lea rdx, aDeviceid; \"DeviceId\"",
            "label": "loc_140E17020",
            "refs": [
              {
                "addr": "0x15090b80d",
                "name": "aDeviceid",
                "string": "DeviceId"
              }
            ]
          },
          {
            "addr": "140e17027",
            "instruction": "lea rcx, [rbp+160h+var_38]"
          },
          {
            "addr": "140e1702e",
            "instruction": "call sub_140002820",
            "refs": [
              {
                "addr": "0x140002820",
                "name": "sub_140002820"
              }
            ]
          },
          {
            "addr": "140e17033",
            "instruction": "nop"
          },
          {
            "addr": "140e17034",
            "instruction": "mov rbx, [rbp+160h+arg_B0]"
          },
          {
            "addr": "140e1703b",
            "instruction": "mov rcx, rax"
          },
          {
            "addr": "140e1703e",
            "instruction": "mov rdx, r14"
          },
          {
            "addr": "140e17041",
            "instruction": "call sub_1400019B0",
            "refs": [
              {
                "addr": "0x1400019b0",
                "name": "sub_1400019B0"
              }
            ]
          },
          {
            "addr": "140e17046",
            "instruction": "mov rcx, r14"
          },
          {
            "addr": "140e17049",
            "instruction": "call sub_1400010E0",
            "refs": [
              {
                "addr": "0x1400010e0",
                "name": "sub_1400010E0"
              }
            ]
          },
          {
            "addr": "140e1704e",
            "instruction": "cmp byte ptr [rbx+28h], 1"
          },
          {
            "addr": "140e17052",
            "instruction": "jnz short loc_140E170CB",
            "refs": [
              {
                "addr": "0x140e170cb",
                "name": "loc_140E170CB"
              }
            ]
          },
          {
            "addr": "140e17054",
            "instruction": "lea rcx, [rbp+160h+var_C8]",
            "label": "loc_140E17054"
          },
          {
            "addr": "140e1705b",
            "instruction": "mov rdx, rbx"
          },
          {
            "addr": "140e1705e",
            "instruction": "call sub_140001560",
            "refs": [
              {
                "addr": "0x140001560",
                "name": "sub_140001560"
              }
            ]
          },
          {
            "addr": "140e17063",
            "instruction": "nop"
          },
          {
            "addr": "140e17064",
            "instruction": "lea rdx, aPartyid; \"PartyId\"",
            "label": "loc_140E17064",
            "refs": [
              {
                "addr": "0x15090991f",
                "name": "aPartyid",
                "string": "PartyId"
              }
            ]
          },
          {
            "addr": "140e1706b",
            "instruction": "lea rcx, [rbp+160h+var_38]"
          },
          {
            "addr": "140e17072",
            "instruction": "call sub_140002820",
            "refs": [
              {
                "addr": "0x140002820",
                "name": "sub_140002820"
              }
            ]
          },
          {
            "addr": "140e17077",
            "instruction": "nop"
          },
          {
            "addr": "140e17078",
            "instruction": "mov rcx, rax"
          },
          {
            "addr": "140e1707b",
            "instruction": "mov rdx, r14"
          },
          {
            "addr": "140e1707e",
            "instruction": "call sub_1400019B0",
            "refs": [
              {
                "addr": "0x1400019b0",
                "name": "sub_1400019B0"
              }
            ]
          },
          {
            "addr": "140e17083",
            "instruction": "mov rcx, r14"
          },
          {
            "addr": "140e17086",
            "instruction": "call sub_1400010E0",
            "refs": [
              {
                "addr": "0x1400010e0",
                "name": "sub_1400010E0"
              }
            ]
          },
          {
            "addr": "140e1708b",
            "instruction": "movzx edx, byte ptr [rbx+20h]"
          },
          {
            "addr": "140e1708f",
            "instruction": "lea rcx, [rbp+160h+var_C8]",
            "label": "loc_140E1708F"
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
            "name": "var_1B0",
            "offset": "0x30",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_1A0",
            "offset": "0x40",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_190",
            "offset": "0x50",
            "size": "0x10",
            "type": "_BYTE[16]"
          },
          {
            "name": "var_180",
            "offset": "0x60",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_170",
            "offset": "0x70",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_160",
            "offset": "0x80",
            "size": "0x10",
            "type": "_BYTE[16]"
          },
          {
            "name": "var_150",
            "offset": "0x90",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_140",
            "offset": "0xa0",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_130",
            "offset": "0xb0",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_120",
            "offset": "0xc0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_118",
            "offset": "0xc8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_110",
            "offset": "0xd0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_108",
            "offset": "0xd8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_100",
            "offset": "0xe0",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_F0",
            "offset": "0xf0",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_E0",
            "offset": "0x100",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_D8",
            "offset": "0x108",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_C8",
            "offset": "0x118",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_B8",
            "offset": "0x128",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_A8",
            "offset": "0x138",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_A0",
            "offset": "0x140",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_98",
            "offset": "0x148",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_88",
            "offset": "0x158",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_78",
            "offset": "0x168",
            "size": "0x10",
            "type": "_BYTE[16]"
          },
          {
            "name": "var_68",
            "offset": "0x178",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_58",
            "offset": "0x188",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_48",
            "offset": "0x198",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_40",
            "offset": "0x1a0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_38",
            "offset": "0x1a8",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_28",
            "offset": "0x1b8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "__saved_registers",
            "offset": "0x1e0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "__return_address",
            "offset": "0x1e8",
            "size": "0x8",
            "type": "_UNKNOWN *"
          },
          {
            "name": "arg_8",
            "offset": "0x1f8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "arg_20",
            "offset": "0x210",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "arg_28",
            "offset": "0x218",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "arg_30",
            "offset": "0x220",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "arg_38",
            "offset": "0x228",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "arg_40",
            "offset": "0x230",
            "size": "0x4",
            "type": "_DWORD"
          },
          {
            "name": "arg_48",
            "offset": "0x238",
            "size": "0x4",
            "type": "_DWORD"
          },
          {
            "name": "arg_50",
            "offset": "0x240",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "arg_58",
            "offset": "0x248",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "arg_60",
            "offset": "0x250",
            "size": "0x4",
            "type": "_DWORD"
          },
          {
            "name": "arg_68",
            "offset": "0x258",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "arg_70",
            "offset": "0x260",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "arg_78",
            "offset": "0x268",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "arg_80",
            "offset": "0x270",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "arg_88",
            "offset": "0x278",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "arg_90",
            "offset": "0x280",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "arg_98",
            "offset": "0x288",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "arg_A0",
            "offset": "0x290",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "arg_A8",
            "offset": "0x298",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "arg_B0",
            "offset": "0x2a0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "arg_B8",
            "offset": "0x2a8",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "arg_C0",
            "offset": "0x2b0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "arg_C8",
            "offset": "0x2b8",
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
            "type": "_QWORD *"
          },
          {
            "name": "arg2",
            "type": "_QWORD *"
          },
          {
            "name": "arg3",
            "type": "const char *"
          },
          {
            "name": "arg4",
            "type": "const char *"
          },
          {
            "name": "arg5",
            "type": "__int64"
          },
          {
            "name": "arg6",
            "type": "_QWORD *"
          },
          {
            "name": "arg7",
            "type": "const char *"
          },
          {
            "name": "arg8",
            "type": "unsigned int"
          },
          {
            "name": "arg9",
            "type": "unsigned int"
          },
          {
            "name": "arg10",
            "type": "const char *"
          },
          {
            "name": "arg11",
            "type": "unsigned __int8"
          },
          {
            "name": "arg12",
            "type": "unsigned int"
          },
          {
            "name": "arg13",
            "type": "char"
          },
          {
            "name": "arg14",
            "type": "__int64"
          },
          {
            "name": "arg15",
            "type": "const char *"
          },
          {
            "name": "arg16",
            "type": "const char *"
          },
          {
            "name": "arg17",
            "type": "unsigned __int8"
          },
          {
            "name": "arg18",
            "type": "__int64"
          },
          {
            "name": "arg19",
            "type": "const char *"
          },
          {
            "name": "arg20",
            "type": "const char *"
          },
          {
            "name": "arg21",
            "type": "const char *"
          },
          {
            "name": "arg22",
            "type": "__int64"
          },
          {
            "name": "arg23",
            "type": "unsigned __int8"
          },
          {
            "name": "arg24",
            "type": "__int64"
          },
          {
            "name": "arg25",
            "type": "__int64"
          }
        ]
      },
      "instruction_count": 500,
      "total_instructions": null,
      "cursor": {
        "next": 500
      }
    },
    {
      "addr": "0x140E16830",
      "asm": {
        "name": "sub_140E16830",
        "start_ea": "0x140e16830",
        "segment": ".text",
        "lines": [
          {
            "addr": "140e17096",
            "instruction": "call sub_1400015F0",
            "refs": [
              {
                "addr": "0x1400015f0",
                "name": "sub_1400015F0"
              }
            ]
          },
          {
            "addr": "140e1709b",
            "instruction": "nop"
          },
          {
            "addr": "140e1709c",
            "instruction": "lea rdx, aIspartyleader; \"IsPartyLeader\"",
            "label": "loc_140E1709C",
            "refs": [
              {
                "addr": "0x150856088",
                "name": "aIspartyleader",
                "string": "IsPartyLeader"
              }
            ]
          },
          {
            "addr": "140e170a3",
            "instruction": "lea rcx, [rbp+160h+var_38]"
          },
          {
            "addr": "140e170aa",
            "instruction": "call sub_140002820",
            "refs": [
              {
                "addr": "0x140002820",
                "name": "sub_140002820"
              }
            ]
          },
          {
            "addr": "140e170af",
            "instruction": "nop"
          },
          {
            "addr": "140e170b0",
            "instruction": "lea rbx, [rbp+160h+var_C8]"
          },
          {
            "addr": "140e170b7",
            "instruction": "mov rcx, rax"
          },
          {
            "addr": "140e170ba",
            "instruction": "mov rdx, rbx"
          },
          {
            "addr": "140e170bd",
            "instruction": "call sub_1400019B0",
            "refs": [
              {
                "addr": "0x1400019b0",
                "name": "sub_1400019B0"
              }
            ]
          },
          {
            "addr": "140e170c2",
            "instruction": "mov rcx, rbx"
          },
          {
            "addr": "140e170c5",
            "instruction": "call sub_1400010E0",
            "refs": [
              {
                "addr": "0x1400010e0",
                "name": "sub_1400010E0"
              }
            ]
          },
          {
            "addr": "140e170ca",
            "instruction": "nop"
          },
          {
            "addr": "140e170cb",
            "instruction": "movzx edx, [rbp+160h+arg_B8]",
            "label": "loc_140E170CB"
          },
          {
            "addr": "140e170d2",
            "instruction": "lea rcx, [rbp+160h+var_C8]"
          },
          {
            "addr": "140e170d9",
            "instruction": "call sub_1400015F0",
            "refs": [
              {
                "addr": "0x1400015f0",
                "name": "sub_1400015F0"
              }
            ]
          },
          {
            "addr": "140e170de",
            "instruction": "nop"
          },
          {
            "addr": "140e170df",
            "instruction": "lea rdx, xmmword_1508848F0",
            "label": "loc_140E170DF",
            "refs": [
              {
                "addr": "0x1508848f0",
                "name": "xmmword_1508848F0"
              }
            ]
          },
          {
            "addr": "140e170e6",
            "instruction": "lea rcx, [rbp+160h+var_38]"
          },
          {
            "addr": "140e170ed",
            "instruction": "call sub_140002820",
            "refs": [
              {
                "addr": "0x140002820",
                "name": "sub_140002820"
              }
            ]
          },
          {
            "addr": "140e170f2",
            "instruction": "nop"
          },
          {
            "addr": "140e170f3",
            "instruction": "mov rbx, [rbp+160h+arg_C0]"
          },
          {
            "addr": "140e170fa",
            "instruction": "mov rcx, rax"
          },
          {
            "addr": "140e170fd",
            "instruction": "mov rdx, r14"
          },
          {
            "addr": "140e17100",
            "instruction": "call sub_1400019B0",
            "refs": [
              {
                "addr": "0x1400019b0",
                "name": "sub_1400019B0"
              }
            ]
          },
          {
            "addr": "140e17105",
            "instruction": "mov rcx, r14"
          },
          {
            "addr": "140e17108",
            "instruction": "call sub_1400010E0",
            "refs": [
              {
                "addr": "0x1400010e0",
                "name": "sub_1400010E0"
              }
            ]
          },
          {
            "addr": "140e1710d",
            "instruction": "nop"
          },
          {
            "addr": "140e1710e",
            "instruction": "lea rdx, [rbp+160h+var_38]",
            "label": "loc_140E1710E"
          },
          {
            "addr": "140e17115",
            "instruction": "mov rcx, rbx"
          },
          {
            "addr": "140e17118",
            "instruction": "mov r8b, 1"
          },
          {
            "addr": "140e1711b",
            "instruction": "call sub_1451E5750",
            "refs": [
              {
                "addr": "0x1451e5750",
                "name": "sub_1451E5750"
              }
            ]
          },
          {
            "addr": "140e17120",
            "instruction": "nop"
          },
          {
            "addr": "140e17121",
            "instruction": "mov rdx, [rbp+160h+arg_C8]"
          },
          {
            "addr": "140e17128",
            "instruction": "cmp byte ptr [rdx+20h], 1"
          },
          {
            "addr": "140e1712c",
            "instruction": "jnz short loc_140E17169",
            "refs": [
              {
                "addr": "0x140e17169",
                "name": "loc_140E17169"
              }
            ]
          },
          {
            "addr": "140e1712e",
            "instruction": "lea rcx, [rbp+160h+var_C8]"
          },
          {
            "addr": "140e17135",
            "instruction": "call sub_140001560",
            "refs": [
              {
                "addr": "0x140001560",
                "name": "sub_140001560"
              }
            ]
          },
          {
            "addr": "140e1713a",
            "instruction": "nop"
          },
          {
            "addr": "140e1713b",
            "instruction": "lea rdx, aNonce_0; \"Nonce\"",
            "label": "loc_140E1713B",
            "refs": [
              {
                "addr": "0x1508e6411",
                "name": "aNonce_0",
                "string": "Nonce"
              }
            ]
          },
          {
            "addr": "140e17142",
            "instruction": "lea rcx, [rbp+160h+var_38]"
          },
          {
            "addr": "140e17149",
            "instruction": "call sub_140002820",
            "refs": [
              {
                "addr": "0x140002820",
                "name": "sub_140002820"
              }
            ]
          },
          {
            "addr": "140e1714e",
            "instruction": "nop"
          },
          {
            "addr": "140e1714f",
            "instruction": "lea rbx, [rbp+160h+var_C8]"
          },
          {
            "addr": "140e17156",
            "instruction": "mov rcx, rax"
          },
          {
            "addr": "140e17159",
            "instruction": "mov rdx, rbx"
          },
          {
            "addr": "140e1715c",
            "instruction": "call sub_1400019B0",
            "refs": [
              {
                "addr": "0x1400019b0",
                "name": "sub_1400019B0"
              }
            ]
          },
          {
            "addr": "140e17161",
            "instruction": "mov rcx, rbx"
          },
          {
            "addr": "140e17164",
            "instruction": "call sub_1400010E0",
            "refs": [
              {
                "addr": "0x1400010e0",
                "name": "sub_1400010E0"
              }
            ]
          },
          {
            "addr": "140e17169",
            "instruction": "mov r8, [rdi]",
            "label": "loc_140E17169"
          },
          {
            "addr": "140e1716c",
            "instruction": "lea rcx, [rbp+160h+var_C8]",
            "label": "loc_140E1716C"
          },
          {
            "addr": "140e17173",
            "instruction": "lea rdx, [rbp+160h+var_38]"
          },
          {
            "addr": "140e1717a",
            "instruction": "call sub_1463182B0",
            "refs": [
              {
                "addr": "0x1463182b0",
                "name": "sub_1463182B0"
              }
            ]
          },
          {
            "addr": "140e1717f",
            "instruction": "nop"
          },
          {
            "addr": "140e17180",
            "instruction": "mov [rbp+160h+var_130], 0"
          },
          {
            "addr": "140e17184",
            "instruction": "cmp [rbp+160h+var_48], 1"
          },
          {
            "addr": "140e1718b",
            "instruction": "jnz loc_140E1724E",
            "refs": [
              {
                "addr": "0x140e1724e",
                "name": "loc_140E1724E"
              }
            ]
          },
          {
            "addr": "140e17191",
            "instruction": "movups xmm0, [rbp+160h+var_C8]"
          },
          {
            "addr": "140e17198",
            "instruction": "movups xmm1, [rbp+160h+var_B8]"
          },
          {
            "addr": "140e1719f",
            "instruction": "movaps [rbp+160h+var_1A0], xmm1"
          },
          {
            "addr": "140e171a3",
            "instruction": "movaps [rbp+160h+var_1B0], xmm0"
          },
          {
            "addr": "140e171a7",
            "instruction": "mov qword ptr [rbp+160h+var_B8], 0"
          },
          {
            "addr": "140e171b2",
            "instruction": "mov qword ptr [rbp+160h+var_B8+8], 0Fh"
          },
          {
            "addr": "140e171bd",
            "instruction": "mov byte ptr [rbp+160h+var_C8], 0"
          },
          {
            "addr": "140e171c4",
            "instruction": "lea rcx, [rbp+160h+var_190]"
          },
          {
            "addr": "140e171c8",
            "instruction": "lea rdx, [rbp+160h+var_A8]"
          },
          {
            "addr": "140e171cf",
            "instruction": "call sub_140001920",
            "refs": [
              {
                "addr": "0x140001920",
                "name": "sub_140001920"
              }
            ]
          },
          {
            "addr": "140e171d4",
            "instruction": "movups xmm0, [rbp+160h+var_98]"
          },
          {
            "addr": "140e171db",
            "instruction": "movups xmm1, [rbp+160h+var_88]"
          },
          {
            "addr": "140e171e2",
            "instruction": "movaps [rbp+160h+var_180], xmm0"
          },
          {
            "addr": "140e171e6",
            "instruction": "movaps [rbp+160h+var_170], xmm1"
          },
          {
            "addr": "140e171ea",
            "instruction": "mov qword ptr [rbp+160h+var_88], 0"
          },
          {
            "addr": "140e171f5",
            "instruction": "mov qword ptr [rbp+160h+var_88+8], 0Fh"
          },
          {
            "addr": "140e17200",
            "instruction": "mov byte ptr [rbp+160h+var_98], 0"
          },
          {
            "addr": "140e17207",
            "instruction": "lea rcx, [rbp+160h+var_160]"
          },
          {
            "addr": "140e1720b",
            "instruction": "lea rdx, [rbp+160h+var_78]"
          },
          {
            "addr": "140e17212",
            "instruction": "call sub_140001920",
            "refs": [
              {
                "addr": "0x140001920",
                "name": "sub_140001920"
              }
            ]
          },
          {
            "addr": "140e17217",
            "instruction": "movups xmm0, [rbp+160h+var_68]"
          },
          {
            "addr": "140e1721e",
            "instruction": "movups xmm1, [rbp+160h+var_58]"
          },
          {
            "addr": "140e17225",
            "instruction": "movaps [rbp+160h+var_150], xmm0"
          },
          {
            "addr": "140e17229",
            "instruction": "movaps [rbp+160h+var_140], xmm1"
          },
          {
            "addr": "140e1722d",
            "instruction": "mov qword ptr [rbp+160h+var_58], 0"
          },
          {
            "addr": "140e17238",
            "instruction": "mov qword ptr [rbp+160h+var_58+8], 0Fh"
          },
          {
            "addr": "140e17243",
            "instruction": "mov byte ptr [rbp+160h+var_68], 0"
          },
          {
            "addr": "140e1724a",
            "instruction": "mov [rbp+160h+var_130], 1"
          },
          {
            "addr": "140e1724e",
            "instruction": "lea rdx, [rbp+160h+var_1B0]",
            "label": "loc_140E1724E"
          },
          {
            "addr": "140e17252",
            "instruction": "lea r8, [rbp+160h+var_100]"
          },
          {
            "addr": "140e17256",
            "instruction": "mov rcx, rsi"
          },
          {
            "addr": "140e17259",
            "instruction": "call sub_140E17AB0",
            "refs": [
              {
                "addr": "0x140e17ab0",
                "name": "sub_140E17AB0"
              }
            ]
          },
          {
            "addr": "140e1725e",
            "instruction": "nop"
          },
          {
            "addr": "140e1725f",
            "instruction": "cmp [rbp+160h+var_48], 1",
            "label": "loc_140E1725F"
          },
          {
            "addr": "140e17266",
            "instruction": "jnz short loc_140E17274",
            "refs": [
              {
                "addr": "0x140e17274",
                "name": "loc_140E17274"
              }
            ]
          },
          {
            "addr": "140e17268",
            "instruction": "lea rcx, [rbp+160h+var_C8]"
          },
          {
            "addr": "140e1726f",
            "instruction": "call sub_140E48E90",
            "refs": [
              {
                "addr": "0x140e48e90",
                "name": "sub_140E48E90"
              }
            ]
          },
          {
            "addr": "140e17274",
            "instruction": "lea rcx, [rbp+160h+var_38]",
            "label": "loc_140E17274"
          },
          {
            "addr": "140e1727b",
            "instruction": "call sub_1400010E0",
            "refs": [
              {
                "addr": "0x1400010e0",
                "name": "sub_1400010E0"
              }
            ]
          },
          {
            "addr": "140e17280",
            "instruction": "lea rcx, [rbp+160h+var_100]"
          },
          {
            "addr": "140e17284",
            "instruction": "call sub_1400010E0",
            "refs": [
              {
                "addr": "0x1400010e0",
                "name": "sub_1400010E0"
              }
            ]
          },
          {
            "addr": "140e17289",
            "instruction": "xorps xmm0, xmm0"
          },
          {
            "addr": "140e1728c",
            "instruction": "mov r14, [rbp+160h+var_40]"
          },
          {
            "addr": "140e17293",
            "instruction": "mov rdi, [r14+8]"
          },
          {
            "addr": "140e17297",
            "instruction": "movups xmmword ptr [r14], xmm0"
          },
          {
            "addr": "140e1729b",
            "instruction": "test rdi, rdi"
          },
          {
            "addr": "140e1729e",
            "instruction": "mov rbx, [rbp+160h+arg_70]"
          },
          {
            "addr": "140e172a5",
            "instruction": "jz short loc_140E17310",
            "refs": [
              {
                "addr": "0x140e17310",
                "name": "loc_140E17310"
              }
            ]
          },
          {
            "addr": "140e172a7",
            "instruction": "lock dec dword ptr [rdi+8]"
          },
          {
            "addr": "140e172ab",
            "instruction": "jnz short loc_140E172D2",
            "refs": [
              {
                "addr": "0x140e172d2",
                "name": "loc_140E172D2"
              }
            ]
          },
          {
            "addr": "140e172ad",
            "instruction": "mov rax, [rdi]"
          },
          {
            "addr": "140e172b0",
            "instruction": "mov rax, [rax]"
          },
          {
            "addr": "140e172b3",
            "instruction": "mov rcx, rdi"
          },
          {
            "addr": "140e172b6",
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
            "addr": "140e172bc",
            "instruction": "lock dec dword ptr [rdi+0Ch]"
          },
          {
            "addr": "140e172c0",
            "instruction": "jnz short loc_140E172D2",
            "refs": [
              {
                "addr": "0x140e172d2",
                "name": "loc_140E172D2"
              }
            ]
          },
          {
            "addr": "140e172c2",
            "instruction": "mov rax, [rdi]"
          },
          {
            "addr": "140e172c5",
            "instruction": "mov rax, [rax+8]"
          },
          {
            "addr": "140e172c9",
            "instruction": "mov rcx, rdi"
          },
          {
            "addr": "140e172cc",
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
            "addr": "140e172d2",
            "instruction": "mov rdi, [r14+8]",
            "label": "loc_140E172D2"
          },
          {
            "addr": "140e172d6",
            "instruction": "mov qword ptr [r14+10h], 0"
          },
          {
            "addr": "140e172de",
            "instruction": "test rdi, rdi"
          },
          {
            "addr": "140e172e1",
            "instruction": "jz short loc_140E17318",
            "refs": [
              {
                "addr": "0x140e17318",
                "name": "loc_140E17318"
              }
            ]
          },
          {
            "addr": "140e172e3",
            "instruction": "lock dec dword ptr [rdi+8]"
          },
          {
            "addr": "140e172e7",
            "instruction": "jnz short loc_140E17318",
            "refs": [
              {
                "addr": "0x140e17318",
                "name": "loc_140E17318"
              }
            ]
          },
          {
            "addr": "140e172e9",
            "instruction": "mov rax, [rdi]"
          },
          {
            "addr": "140e172ec",
            "instruction": "mov rax, [rax]"
          },
          {
            "addr": "140e172ef",
            "instruction": "mov rcx, rdi"
          },
          {
            "addr": "140e172f2",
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
            "addr": "140e172f8",
            "instruction": "lock dec dword ptr [rdi+0Ch]"
          },
          {
            "addr": "140e172fc",
            "instruction": "jnz short loc_140E17318",
            "refs": [
              {
                "addr": "0x140e17318",
                "name": "loc_140E17318"
              }
            ]
          },
          {
            "addr": "140e172fe",
            "instruction": "mov rax, [rdi]"
          },
          {
            "addr": "140e17301",
            "instruction": "mov rax, [rax+8]"
          },
          {
            "addr": "140e17305",
            "instruction": "mov rcx, rdi"
          },
          {
            "addr": "140e17308",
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
            "addr": "140e1730e",
            "instruction": "jmp short loc_140E17318",
            "refs": [
              {
                "addr": "0x140e17318",
                "name": "loc_140E17318"
              }
            ]
          },
          {
            "addr": "140e17310",
            "instruction": "mov qword ptr [r14+10h], 0",
            "label": "loc_140E17310"
          },
          {
            "addr": "140e17318",
            "instruction": "cmp byte ptr [rbx+80h], 1",
            "label": "loc_140E17318"
          },
          {
            "addr": "140e1731f",
            "instruction": "jnz short loc_140E17329",
            "refs": [
              {
                "addr": "0x140e17329",
                "name": "loc_140E17329"
              }
            ]
          },
          {
            "addr": "140e17321",
            "instruction": "mov rcx, rbx"
          },
          {
            "addr": "140e17324",
            "instruction": "call sub_140E48E90",
            "refs": [
              {
                "addr": "0x140e48e90",
                "name": "sub_140E48E90"
              }
            ]
          },
          {
            "addr": "140e17329",
            "instruction": "mov rdi, [rbp+160h+arg_78]",
            "label": "loc_140E17329"
          },
          {
            "addr": "140e17330",
            "instruction": "mov rax, [rdi+18h]"
          },
          {
            "addr": "140e17334",
            "instruction": "cmp rax, 10h"
          },
          {
            "addr": "140e17338",
            "instruction": "jb short loc_140E1736E",
            "refs": [
              {
                "addr": "0x140e1736e",
                "name": "loc_140E1736E"
              }
            ]
          },
          {
            "addr": "140e1733a",
            "instruction": "mov rcx, [rdi]"
          },
          {
            "addr": "140e1733d",
            "instruction": "lea rdx, [rax+1]"
          },
          {
            "addr": "140e17341",
            "instruction": "cmp rdx, 1000h"
          },
          {
            "addr": "140e17348",
            "instruction": "jb short loc_140E17369",
            "refs": [
              {
                "addr": "0x140e17369",
                "name": "loc_140E17369"
              }
            ]
          },
          {
            "addr": "140e1734a",
            "instruction": "mov r8, [rcx-8]"
          },
          {
            "addr": "140e1734e",
            "instruction": "add rcx, 0FFFFFFFFFFFFFFF8h"
          },
          {
            "addr": "140e17352",
            "instruction": "sub rcx, r8"
          },
          {
            "addr": "140e17355",
            "instruction": "cmp rcx, 20h ; ' '"
          },
          {
            "addr": "140e17359",
            "instruction": "jnb loc_140E17416",
            "refs": [
              {
                "addr": "0x140e17416",
                "name": "loc_140E17416"
              }
            ]
          },
          {
            "addr": "140e1735f",
            "instruction": "add rax, 28h ; '('"
          },
          {
            "addr": "140e17363",
            "instruction": "mov rdx, rax"
          },
          {
            "addr": "140e17366",
            "instruction": "mov rcx, r8"
          },
          {
            "addr": "140e17369",
            "instruction": "call sub_1500BAE10",
            "label": "loc_140E17369",
            "refs": [
              {
                "addr": "0x1500bae10",
                "name": "sub_1500BAE10"
              }
            ]
          },
          {
            "addr": "140e1736e",
            "instruction": "mov qword ptr [rdi+10h], 0",
            "label": "loc_140E1736E"
          },
          {
            "addr": "140e17376",
            "instruction": "mov qword ptr [rdi+18h], 0Fh"
          },
          {
            "addr": "140e1737e",
            "instruction": "mov byte ptr [rdi], 0"
          },
          {
            "addr": "140e17381",
            "instruction": "mov rcx, [rbp+160h+arg_80]"
          },
          {
            "addr": "140e17388",
            "instruction": "mov rax, [rcx+18h]"
          },
          {
            "addr": "140e1738c",
            "instruction": "cmp rax, 10h"
          },
          {
            "addr": "140e17390",
            "instruction": "jb short loc_140E173C2",
            "refs": [
              {
                "addr": "0x140e173c2",
                "name": "loc_140E173C2"
              }
            ]
          },
          {
            "addr": "140e17392",
            "instruction": "mov rcx, [rcx]"
          },
          {
            "addr": "140e17395",
            "instruction": "lea rdx, [rax+1]"
          },
          {
            "addr": "140e17399",
            "instruction": "cmp rdx, 1000h"
          },
          {
            "addr": "140e173a0",
            "instruction": "jb short loc_140E173BD",
            "refs": [
              {
                "addr": "0x140e173bd",
                "name": "loc_140E173BD"
              }
            ]
          },
          {
            "addr": "140e173a2",
            "instruction": "mov r8, [rcx-8]"
          },
          {
            "addr": "140e173a6",
            "instruction": "add rcx, 0FFFFFFFFFFFFFFF8h"
          },
          {
            "addr": "140e173aa",
            "instruction": "sub rcx, r8"
          },
          {
            "addr": "140e173ad",
            "instruction": "cmp rcx, 20h ; ' '"
          },
          {
            "addr": "140e173b1",
            "instruction": "jnb short loc_140E17416",
            "refs": [
              {
                "addr": "0x140e17416",
                "name": "loc_140E17416"
              }
            ]
          },
          {
            "addr": "140e173b3",
            "instruction": "add rax, 28h ; '('"
          },
          {
            "addr": "140e173b7",
            "instruction": "mov rdx, rax"
          },
          {
            "addr": "140e173ba",
            "instruction": "mov rcx, r8"
          },
          {
            "addr": "140e173bd",
            "instruction": "call sub_1500BAE10",
            "label": "loc_140E173BD",
            "refs": [
              {
                "addr": "0x1500bae10",
                "name": "sub_1500BAE10"
              }
            ]
          },
          {
            "addr": "140e173c2",
            "instruction": "mov rax, rsi",
            "label": "loc_140E173C2"
          },
          {
            "addr": "140e173c5",
            "instruction": "add rsp, 1C0h"
          },
          {
            "addr": "140e173cc",
            "instruction": "pop rbx"
          },
          {
            "addr": "140e173cd",
            "instruction": "pop rdi"
          },
          {
            "addr": "140e173ce",
            "instruction": "pop rsi"
          },
          {
            "addr": "140e173cf",
            "instruction": "pop r14"
          },
          {
            "addr": "140e173d1",
            "instruction": "pop rbp"
          },
          {
            "addr": "140e173d2",
            "instruction": "retn"
          },
          {
            "addr": "140e173d3",
            "instruction": "lea rcx, dword_1539AC750",
            "label": "loc_140E173D3",
            "refs": [
              {
                "addr": "0x1539ac750",
                "name": "dword_1539AC750"
              }
            ]
          },
          {
            "addr": "140e173da",
            "instruction": "call sub_1500BE3C0",
            "refs": [
              {
                "addr": "0x1500be3c0",
                "name": "sub_1500BE3C0"
              }
            ]
          },
          {
            "addr": "140e173df",
            "instruction": "cmp cs:dword_1539AC750, 0FFFFFFFFh",
            "refs": [
              {
                "addr": "0x1539ac750",
                "name": "dword_1539AC750"
              }
            ]
          },
          {
            "addr": "140e173e6",
            "instruction": "jnz loc_140E16C3C",
            "refs": [
              {
                "addr": "0x140e16c3c",
                "name": "loc_140E16C3C"
              }
            ]
          },
          {
            "addr": "140e173ec",
            "instruction": "lea rcx, qword_1539AC518",
            "label": "loc_140E173EC",
            "refs": [
              {
                "addr": "0x1539ac518",
                "name": "qword_1539AC518"
              }
            ]
          },
          {
            "addr": "140e173f3",
            "instruction": "call sub_140F48890",
            "refs": [
              {
                "addr": "0x140f48890",
                "name": "sub_140F48890"
              }
            ]
          },
          {
            "addr": "140e173f8",
            "instruction": "nop"
          },
          {
            "addr": "140e173f9",
            "instruction": "lea rcx, sub_140F4A0B0; void (__cdecl *)()",
            "label": "loc_140E173F9",
            "comments": [
              "void (__cdecl *)()"
            ],
            "refs": [
              {
                "addr": "0x140f4a0b0",
                "name": "sub_140F4A0B0"
              }
            ]
          },
          {
            "addr": "140e17400",
            "instruction": "call atexit",
            "refs": [
              {
                "addr": "0x1500bae50",
                "name": "atexit"
              }
            ]
          },
          {
            "addr": "140e17405",
            "instruction": "lea rcx, dword_1539AC750",
            "refs": [
              {
                "addr": "0x1539ac750",
                "name": "dword_1539AC750"
              }
            ]
          },
          {
            "addr": "140e1740c",
            "instruction": "call _Init_thread_footer",
            "refs": [
              {
                "addr": "0x1500be480",
                "name": "_Init_thread_footer"
              }
            ]
          },
          {
            "addr": "140e17411",
            "instruction": "jmp loc_140E16C3C",
            "refs": [
              {
                "addr": "0x140e16c3c",
                "name": "loc_140E16C3C"
              }
            ]
          },
          {
            "addr": "140e17416",
            "instruction": "mov [rsp+1E0h+Reserved], 0; Reserved",
            "label": "loc_140E17416",
            "comments": [
              "Reserved"
            ]
          },
          {
            "addr": "140e1741f",
            "instruction": "xor ecx, ecx; Expression",
            "comments": [
              "Expression"
            ]
          },
          {
            "addr": "140e17421",
            "instruction": "xor edx, edx; FunctionName",
            "comments": [
              "FunctionName"
            ]
          },
          {
            "addr": "140e17423",
            "instruction": "xor r8d, r8d; FileName",
            "comments": [
              "FileName"
            ]
          },
          {
            "addr": "140e17426",
            "instruction": "xor r9d, r9d; LineNo",
            "comments": [
              "LineNo"
            ]
          },
          {
            "addr": "140e17429",
            "instruction": "call cs:_invoke_watson",
            "refs": [
              {
                "addr": "0x150cce8d0",
                "name": "_invoke_watson"
              }
            ]
          },
          {
            "addr": "140e17430",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_140E17430"
          },
          {
            "addr": "140e17435",
            "instruction": "push rbp"
          },
          {
            "addr": "140e17436",
            "instruction": "push r14"
          },
          {
            "addr": "140e17438",
            "instruction": "push rsi"
          },
          {
            "addr": "140e17439",
            "instruction": "push rdi"
          },
          {
            "addr": "140e1743a",
            "instruction": "push rbx"
          },
          {
            "addr": "140e1743b",
            "instruction": "sub rsp, 30h"
          },
          {
            "addr": "140e1743f",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "140e17446",
            "instruction": "lea rcx, [rbp+160h+var_C8]"
          },
          {
            "addr": "140e1744d",
            "instruction": "call sub_1400010E0",
            "refs": [
              {
                "addr": "0x1400010e0",
                "name": "sub_1400010E0"
              }
            ]
          },
          {
            "addr": "140e17452",
            "instruction": "nop"
          },
          {
            "addr": "140e17453",
            "instruction": "add rsp, 30h"
          },
          {
            "addr": "140e17457",
            "instruction": "pop rbx"
          },
          {
            "addr": "140e17458",
            "instruction": "pop rdi"
          },
          {
            "addr": "140e17459",
            "instruction": "pop rsi"
          },
          {
            "addr": "140e1745a",
            "instruction": "pop r14"
          },
          {
            "addr": "140e1745c",
            "instruction": "pop rbp"
          },
          {
            "addr": "140e1745d",
            "instruction": "retn"
          },
          {
            "addr": "140e17460",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_140E17460"
          },
          {
            "addr": "140e17465",
            "instruction": "push rbp"
          },
          {
            "addr": "140e17466",
            "instruction": "push r14"
          },
          {
            "addr": "140e17468",
            "instruction": "push rsi"
          },
          {
            "addr": "140e17469",
            "instruction": "push rdi"
          },
          {
            "addr": "140e1746a",
            "instruction": "push rbx"
          },
          {
            "addr": "140e1746b",
            "instruction": "sub rsp, 30h"
          },
          {
            "addr": "140e1746f",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "140e17476",
            "instruction": "lea rcx, [rbp+160h+var_C8]"
          },
          {
            "addr": "140e1747d",
            "instruction": "call sub_1400010E0",
            "refs": [
              {
                "addr": "0x1400010e0",
                "name": "sub_1400010E0"
              }
            ]
          },
          {
            "addr": "140e17482",
            "instruction": "nop"
          },
          {
            "addr": "140e17483",
            "instruction": "add rsp, 30h"
          },
          {
            "addr": "140e17487",
            "instruction": "pop rbx"
          },
          {
            "addr": "140e17488",
            "instruction": "pop rdi"
          },
          {
            "addr": "140e17489",
            "instruction": "pop rsi"
          },
          {
            "addr": "140e1748a",
            "instruction": "pop r14"
          },
          {
            "addr": "140e1748c",
            "instruction": "pop rbp"
          },
          {
            "addr": "140e1748d",
            "instruction": "retn"
          },
          {
            "addr": "140e17490",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_140E17490"
          },
          {
            "addr": "140e17495",
            "instruction": "push rbp"
          },
          {
            "addr": "140e17496",
            "instruction": "push r14"
          },
          {
            "addr": "140e17498",
            "instruction": "push rsi"
          },
          {
            "addr": "140e17499",
            "instruction": "push rdi"
          },
          {
            "addr": "140e1749a",
            "instruction": "push rbx"
          },
          {
            "addr": "140e1749b",
            "instruction": "sub rsp, 30h"
          },
          {
            "addr": "140e1749f",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "140e174a6",
            "instruction": "lea rcx, [rbp+160h+var_C8]"
          },
          {
            "addr": "140e174ad",
            "instruction": "call sub_1400010E0",
            "refs": [
              {
                "addr": "0x1400010e0",
                "name": "sub_1400010E0"
              }
            ]
          },
          {
            "addr": "140e174b2",
            "instruction": "nop"
          },
          {
            "addr": "140e174b3",
            "instruction": "add rsp, 30h"
          },
          {
            "addr": "140e174b7",
            "instruction": "pop rbx"
          },
          {
            "addr": "140e174b8",
            "instruction": "pop rdi"
          },
          {
            "addr": "140e174b9",
            "instruction": "pop rsi"
          },
          {
            "addr": "140e174ba",
            "instruction": "pop r14"
          },
          {
            "addr": "140e174bc",
            "instruction": "pop rbp"
          },
          {
            "addr": "140e174bd",
            "instruction": "retn"
          },
          {
            "addr": "140e174c0",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_140E174C0"
          },
          {
            "addr": "140e174c5",
            "instruction": "push rbp"
          },
          {
            "addr": "140e174c6",
            "instruction": "push r14"
          },
          {
            "addr": "140e174c8",
            "instruction": "push rsi"
          },
          {
            "addr": "140e174c9",
            "instruction": "push rdi"
          },
          {
            "addr": "140e174ca",
            "instruction": "push rbx"
          },
          {
            "addr": "140e174cb",
            "instruction": "sub rsp, 30h"
          },
          {
            "addr": "140e174cf",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "140e174d6",
            "instruction": "lea rcx, [rbp+160h+var_C8]"
          },
          {
            "addr": "140e174dd",
            "instruction": "call sub_1400010E0",
            "refs": [
              {
                "addr": "0x1400010e0",
                "name": "sub_1400010E0"
              }
            ]
          },
          {
            "addr": "140e174e2",
            "instruction": "nop"
          },
          {
            "addr": "140e174e3",
            "instruction": "add rsp, 30h"
          },
          {
            "addr": "140e174e7",
            "instruction": "pop rbx"
          },
          {
            "addr": "140e174e8",
            "instruction": "pop rdi"
          },
          {
            "addr": "140e174e9",
            "instruction": "pop rsi"
          },
          {
            "addr": "140e174ea",
            "instruction": "pop r14"
          },
          {
            "addr": "140e174ec",
            "instruction": "pop rbp"
          },
          {
            "addr": "140e174ed",
            "instruction": "retn"
          },
          {
            "addr": "140e174f0",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_140E174F0"
          },
          {
            "addr": "140e174f5",
            "instruction": "push rbp"
          },
          {
            "addr": "140e174f6",
            "instruction": "push r14"
          },
          {
            "addr": "140e174f8",
            "instruction": "push rsi"
          },
          {
            "addr": "140e174f9",
            "instruction": "push rdi"
          },
          {
            "addr": "140e174fa",
            "instruction": "push rbx"
          },
          {
            "addr": "140e174fb",
            "instruction": "sub rsp, 30h"
          },
          {
            "addr": "140e174ff",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "140e17506",
            "instruction": "lea rcx, [rbp+160h+var_C8]"
          },
          {
            "addr": "140e1750d",
            "instruction": "call sub_1400010E0",
            "refs": [
              {
                "addr": "0x1400010e0",
                "name": "sub_1400010E0"
              }
            ]
          },
          {
            "addr": "140e17512",
            "instruction": "nop"
          },
          {
            "addr": "140e17513",
            "instruction": "add rsp, 30h"
          },
          {
            "addr": "140e17517",
            "instruction": "pop rbx"
          },
          {
            "addr": "140e17518",
            "instruction": "pop rdi"
          },
          {
            "addr": "140e17519",
            "instruction": "pop rsi"
          },
          {
            "addr": "140e1751a",
            "instruction": "pop r14"
          },
          {
            "addr": "140e1751c",
            "instruction": "pop rbp"
          },
          {
            "addr": "140e1751d",
            "instruction": "retn"
          },
          {
            "addr": "140e17520",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_140E17520"
          },
          {
            "addr": "140e17525",
            "instruction": "push rbp"
          },
          {
            "addr": "140e17526",
            "instruction": "push r14"
          },
          {
            "addr": "140e17528",
            "instruction": "push rsi"
          },
          {
            "addr": "140e17529",
            "instruction": "push rdi"
          },
          {
            "addr": "140e1752a",
            "instruction": "push rbx"
          },
          {
            "addr": "140e1752b",
            "instruction": "sub rsp, 30h"
          },
          {
            "addr": "140e1752f",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "140e17536",
            "instruction": "lea rcx, [rbp+160h+var_F0]"
          },
          {
            "addr": "140e1753a",
            "instruction": "call sub_14002AF30",
            "refs": [
              {
                "addr": "0x14002af30",
                "name": "sub_14002AF30"
              }
            ]
          },
          {
            "addr": "140e1753f",
            "instruction": "nop"
          },
          {
            "addr": "140e17540",
            "instruction": "add rsp, 30h"
          },
          {
            "addr": "140e17544",
            "instruction": "pop rbx"
          },
          {
            "addr": "140e17545",
            "instruction": "pop rdi"
          },
          {
            "addr": "140e17546",
            "instruction": "pop rsi"
          },
          {
            "addr": "140e17547",
            "instruction": "pop r14"
          },
          {
            "addr": "140e17549",
            "instruction": "pop rbp"
          },
          {
            "addr": "140e1754a",
            "instruction": "retn"
          },
          {
            "addr": "140e17550",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_140E17550"
          },
          {
            "addr": "140e17555",
            "instruction": "push rbp"
          },
          {
            "addr": "140e17556",
            "instruction": "push r14"
          },
          {
            "addr": "140e17558",
            "instruction": "push rsi"
          },
          {
            "addr": "140e17559",
            "instruction": "push rdi"
          },
          {
            "addr": "140e1755a",
            "instruction": "push rbx"
          },
          {
            "addr": "140e1755b",
            "instruction": "sub rsp, 30h"
          },
          {
            "addr": "140e1755f",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "140e17566",
            "instruction": "lea rcx, [rbp+160h+var_C8]"
          },
          {
            "addr": "140e1756d",
            "instruction": "call sub_1400010E0",
            "refs": [
              {
                "addr": "0x1400010e0",
                "name": "sub_1400010E0"
              }
            ]
          },
          {
            "addr": "140e17572",
            "instruction": "nop"
          },
          {
            "addr": "140e17573",
            "instruction": "add rsp, 30h"
          },
          {
            "addr": "140e17577",
            "instruction": "pop rbx"
          },
          {
            "addr": "140e17578",
            "instruction": "pop rdi"
          },
          {
            "addr": "140e17579",
            "instruction": "pop rsi"
          },
          {
            "addr": "140e1757a",
            "instruction": "pop r14"
          },
          {
            "addr": "140e1757c",
            "instruction": "pop rbp"
          },
          {
            "addr": "140e1757d",
            "instruction": "retn"
          },
          {
            "addr": "140e17580",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_140E17580"
          },
          {
            "addr": "140e17585",
            "instruction": "push rbp"
          },
          {
            "addr": "140e17586",
            "instruction": "push r14"
          },
          {
            "addr": "140e17588",
            "instruction": "push rsi"
          },
          {
            "addr": "140e17589",
            "instruction": "push rdi"
          },
          {
            "addr": "140e1758a",
            "instruction": "push rbx"
          },
          {
            "addr": "140e1758b",
            "instruction": "sub rsp, 30h"
          },
          {
            "addr": "140e1758f",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "140e17596",
            "instruction": "lea rcx, [rbp+160h+var_C8]"
          },
          {
            "addr": "140e1759d",
            "instruction": "call sub_1400010E0",
            "refs": [
              {
                "addr": "0x1400010e0",
                "name": "sub_1400010E0"
              }
            ]
          },
          {
            "addr": "140e175a2",
            "instruction": "nop"
          },
          {
            "addr": "140e175a3",
            "instruction": "add rsp, 30h"
          },
          {
            "addr": "140e175a7",
            "instruction": "pop rbx"
          },
          {
            "addr": "140e175a8",
            "instruction": "pop rdi"
          },
          {
            "addr": "140e175a9",
            "instruction": "pop rsi"
          },
          {
            "addr": "140e175aa",
            "instruction": "pop r14"
          },
          {
            "addr": "140e175ac",
            "instruction": "pop rbp"
          },
          {
            "addr": "140e175ad",
            "instruction": "retn"
          },
          {
            "addr": "140e175b0",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_140E175B0"
          },
          {
            "addr": "140e175b5",
            "instruction": "push rbp"
          },
          {
            "addr": "140e175b6",
            "instruction": "push r14"
          },
          {
            "addr": "140e175b8",
            "instruction": "push rsi"
          },
          {
            "addr": "140e175b9",
            "instruction": "push rdi"
          },
          {
            "addr": "140e175ba",
            "instruction": "push rbx"
          },
          {
            "addr": "140e175bb",
            "instruction": "sub rsp, 30h"
          },
          {
            "addr": "140e175bf",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "140e175c6",
            "instruction": "lea rcx, [rbp+160h+var_C8]"
          },
          {
            "addr": "140e175cd",
            "instruction": "call sub_1400010E0",
            "refs": [
              {
                "addr": "0x1400010e0",
                "name": "sub_1400010E0"
              }
            ]
          },
          {
            "addr": "140e175d2",
            "instruction": "nop"
          },
          {
            "addr": "140e175d3",
            "instruction": "add rsp, 30h"
          },
          {
            "addr": "140e175d7",
            "instruction": "pop rbx"
          },
          {
            "addr": "140e175d8",
            "instruction": "pop rdi"
          },
          {
            "addr": "140e175d9",
            "instruction": "pop rsi"
          },
          {
            "addr": "140e175da",
            "instruction": "pop r14"
          },
          {
            "addr": "140e175dc",
            "instruction": "pop rbp"
          },
          {
            "addr": "140e175dd",
            "instruction": "retn"
          },
          {
            "addr": "140e175e0",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_140E175E0"
          },
          {
            "addr": "140e175e5",
            "instruction": "push rbp"
          },
          {
            "addr": "140e175e6",
            "instruction": "push r14"
          },
          {
            "addr": "140e175e8",
            "instruction": "push rsi"
          },
          {
            "addr": "140e175e9",
            "instruction": "push rdi"
          },
          {
            "addr": "140e175ea",
            "instruction": "push rbx"
          },
          {
            "addr": "140e175eb",
            "instruction": "sub rsp, 30h"
          },
          {
            "addr": "140e175ef",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "140e175f6",
            "instruction": "lea rcx, dword_1539AC750",
            "refs": [
              {
                "addr": "0x1539ac750",
                "name": "dword_1539AC750"
              }
            ]
          },
          {
            "addr": "140e175fd",
            "instruction": "call sub_1500BE440",
            "refs": [
              {
                "addr": "0x1500be440",
                "name": "sub_1500BE440"
              }
            ]
          },
          {
            "addr": "140e17602",
            "instruction": "nop"
          },
          {
            "addr": "140e17603",
            "instruction": "add rsp, 30h"
          },
          {
            "addr": "140e17607",
            "instruction": "pop rbx"
          },
          {
            "addr": "140e17608",
            "instruction": "pop rdi"
          },
          {
            "addr": "140e17609",
            "instruction": "pop rsi"
          },
          {
            "addr": "140e1760a",
            "instruction": "pop r14"
          },
          {
            "addr": "140e1760c",
            "instruction": "pop rbp"
          },
          {
            "addr": "140e1760d",
            "instruction": "retn"
          },
          {
            "addr": "140e17610",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_140E17610"
          },
          {
            "addr": "140e17615",
            "instruction": "push rbp"
          },
          {
            "addr": "140e17616",
            "instruction": "push r14"
          },
          {
            "addr": "140e17618",
            "instruction": "push rsi"
          },
          {
            "addr": "140e17619",
            "instruction": "push rdi"
          },
          {
            "addr": "140e1761a",
            "instruction": "push rbx"
          },
          {
            "addr": "140e1761b",
            "instruction": "sub rsp, 30h"
          },
          {
            "addr": "140e1761f",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "140e17626",
            "instruction": "lea rcx, [rbp+160h+var_C8]"
          },
          {
            "addr": "140e1762d",
            "instruction": "call sub_1400010E0",
            "refs": [
              {
                "addr": "0x1400010e0",
                "name": "sub_1400010E0"
              }
            ]
          },
          {
            "addr": "140e17632",
            "instruction": "nop"
          },
          {
            "addr": "140e17633",
            "instruction": "add rsp, 30h"
          },
          {
            "addr": "140e17637",
            "instruction": "pop rbx"
          },
          {
            "addr": "140e17638",
            "instruction": "pop rdi"
          },
          {
            "addr": "140e17639",
            "instruction": "pop rsi"
          },
          {
            "addr": "140e1763a",
            "instruction": "pop r14"
          },
          {
            "addr": "140e1763c",
            "instruction": "pop rbp"
          },
          {
            "addr": "140e1763d",
            "instruction": "retn"
          },
          {
            "addr": "140e17640",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_140E17640"
          },
          {
            "addr": "140e17645",
            "instruction": "push rbp"
          },
          {
            "addr": "140e17646",
            "instruction": "push r14"
          },
          {
            "addr": "140e17648",
            "instruction": "push rsi"
          },
          {
            "addr": "140e17649",
            "instruction": "push rdi"
          },
          {
            "addr": "140e1764a",
            "instruction": "push rbx"
          },
          {
            "addr": "140e1764b",
            "instruction": "sub rsp, 30h"
          },
          {
            "addr": "140e1764f",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "140e17656",
            "instruction": "lea rcx, [rbp+160h+var_C8]"
          },
          {
            "addr": "140e1765d",
            "instruction": "call sub_1400010E0",
            "refs": [
              {
                "addr": "0x1400010e0",
                "name": "sub_1400010E0"
              }
            ]
          },
          {
            "addr": "140e17662",
            "instruction": "nop"
          },
          {
            "addr": "140e17663",
            "instruction": "add rsp, 30h"
          },
          {
            "addr": "140e17667",
            "instruction": "pop rbx"
          },
          {
            "addr": "140e17668",
            "instruction": "pop rdi"
          },
          {
            "addr": "140e17669",
            "instruction": "pop rsi"
          },
          {
            "addr": "140e1766a",
            "instruction": "pop r14"
          },
          {
            "addr": "140e1766c",
            "instruction": "pop rbp"
          },
          {
            "addr": "140e1766d",
            "instruction": "retn"
          },
          {
            "addr": "140e17670",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_140E17670"
          },
          {
            "addr": "140e17675",
            "instruction": "push rbp"
          },
          {
            "addr": "140e17676",
            "instruction": "push r14"
          },
          {
            "addr": "140e17678",
            "instruction": "push rsi"
          },
          {
            "addr": "140e17679",
            "instruction": "push rdi"
          },
          {
            "addr": "140e1767a",
            "instruction": "push rbx"
          },
          {
            "addr": "140e1767b",
            "instruction": "sub rsp, 30h"
          },
          {
            "addr": "140e1767f",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "140e17686",
            "instruction": "lea rcx, [rbp+160h+var_C8]"
          },
          {
            "addr": "140e1768d",
            "instruction": "call sub_1400010E0",
            "refs": [
              {
                "addr": "0x1400010e0",
                "name": "sub_1400010E0"
              }
            ]
          },
          {
            "addr": "140e17692",
            "instruction": "nop"
          },
          {
            "addr": "140e17693",
            "instruction": "add rsp, 30h"
          },
          {
            "addr": "140e17697",
            "instruction": "pop rbx"
          },
          {
            "addr": "140e17698",
            "instruction": "pop rdi"
          },
          {
            "addr": "140e17699",
            "instruction": "pop rsi"
          },
          {
            "addr": "140e1769a",
            "instruction": "pop r14"
          },
          {
            "addr": "140e1769c",
            "instruction": "pop rbp"
          },
          {
            "addr": "140e1769d",
            "instruction": "retn"
          },
          {
            "addr": "140e176a0",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_140E176A0"
          },
          {
            "addr": "140e176a5",
            "instruction": "push rbp"
          },
          {
            "addr": "140e176a6",
            "instruction": "push r14"
          },
          {
            "addr": "140e176a8",
            "instruction": "push rsi"
          },
          {
            "addr": "140e176a9",
            "instruction": "push rdi"
          },
          {
            "addr": "140e176aa",
            "instruction": "push rbx"
          },
          {
            "addr": "140e176ab",
            "instruction": "sub rsp, 30h"
          },
          {
            "addr": "140e176af",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "140e176b6",
            "instruction": "lea rcx, [rbp+160h+var_C8]"
          },
          {
            "addr": "140e176bd",
            "instruction": "call sub_1400010E0",
            "refs": [
              {
                "addr": "0x1400010e0",
                "name": "sub_1400010E0"
              }
            ]
          },
          {
            "addr": "140e176c2",
            "instruction": "nop"
          },
          {
            "addr": "140e176c3",
            "instruction": "add rsp, 30h"
          },
          {
            "addr": "140e176c7",
            "instruction": "pop rbx"
          },
          {
            "addr": "140e176c8",
            "instruction": "pop rdi"
          },
          {
            "addr": "140e176c9",
            "instruction": "pop rsi"
          },
          {
            "addr": "140e176ca",
            "instruction": "pop r14"
          },
          {
            "addr": "140e176cc",
            "instruction": "pop rbp"
          },
          {
            "addr": "140e176cd",
            "instruction": "retn"
          },
          {
            "addr": "140e176d0",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_140E176D0"
          },
          {
            "addr": "140e176d5",
            "instruction": "push rbp"
          },
          {
            "addr": "140e176d6",
            "instruction": "push r14"
          },
          {
            "addr": "140e176d8",
            "instruction": "push rsi"
          },
          {
            "addr": "140e176d9",
            "instruction": "push rdi"
          },
          {
            "addr": "140e176da",
            "instruction": "push rbx"
          },
          {
            "addr": "140e176db",
            "instruction": "sub rsp, 30h"
          },
          {
            "addr": "140e176df",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "140e176e6",
            "instruction": "lea rcx, [rbp+160h+var_C8]"
          },
          {
            "addr": "140e176ed",
            "instruction": "call sub_1400010E0",
            "refs": [
              {
                "addr": "0x1400010e0",
                "name": "sub_1400010E0"
              }
            ]
          },
          {
            "addr": "140e176f2",
            "instruction": "nop"
          },
          {
            "addr": "140e176f3",
            "instruction": "add rsp, 30h"
          },
          {
            "addr": "140e176f7",
            "instruction": "pop rbx"
          },
          {
            "addr": "140e176f8",
            "instruction": "pop rdi"
          },
          {
            "addr": "140e176f9",
            "instruction": "pop rsi"
          },
          {
            "addr": "140e176fa",
            "instruction": "pop r14"
          },
          {
            "addr": "140e176fc",
            "instruction": "pop rbp"
          },
          {
            "addr": "140e176fd",
            "instruction": "retn"
          },
          {
            "addr": "140e17700",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_140E17700"
          },
          {
            "addr": "140e17705",
            "instruction": "push rbp"
          },
          {
            "addr": "140e17706",
            "instruction": "push r14"
          },
          {
            "addr": "140e17708",
            "instruction": "push rsi"
          },
          {
            "addr": "140e17709",
            "instruction": "push rdi"
          },
          {
            "addr": "140e1770a",
            "instruction": "push rbx"
          },
          {
            "addr": "140e1770b",
            "instruction": "sub rsp, 30h"
          },
          {
            "addr": "140e1770f",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "140e17716",
            "instruction": "lea rcx, [rbp+160h+var_C8]"
          },
          {
            "addr": "140e1771d",
            "instruction": "call sub_1400010E0",
            "refs": [
              {
                "addr": "0x1400010e0",
                "name": "sub_1400010E0"
              }
            ]
          },
          {
            "addr": "140e17722",
            "instruction": "nop"
          },
          {
            "addr": "140e17723",
            "instruction": "add rsp, 30h"
          },
          {
            "addr": "140e17727",
            "instruction": "pop rbx"
          },
          {
            "addr": "140e17728",
            "instruction": "pop rdi"
          },
          {
            "addr": "140e17729",
            "instruction": "pop rsi"
          },
          {
            "addr": "140e1772a",
            "instruction": "pop r14"
          },
          {
            "addr": "140e1772c",
            "instruction": "pop rbp"
          },
          {
            "addr": "140e1772d",
            "instruction": "retn"
          },
          {
            "addr": "140e17730",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_140E17730"
          },
          {
            "addr": "140e17735",
            "instruction": "push rbp"
          },
          {
            "addr": "140e17736",
            "instruction": "push r14"
          },
          {
            "addr": "140e17738",
            "instruction": "push rsi"
          },
          {
            "addr": "140e17739",
            "instruction": "push rdi"
          },
          {
            "addr": "140e1773a",
            "instruction": "push rbx"
          },
          {
            "addr": "140e1773b",
            "instruction": "sub rsp, 30h"
          },
          {
            "addr": "140e1773f",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "140e17746",
            "instruction": "lea rcx, [rbp+160h+var_C8]"
          },
          {
            "addr": "140e1774d",
            "instruction": "call sub_1400010E0",
            "refs": [
              {
                "addr": "0x1400010e0",
                "name": "sub_1400010E0"
              }
            ]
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
            "name": "var_1B0",
            "offset": "0x30",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_1A0",
            "offset": "0x40",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_190",
            "offset": "0x50",
            "size": "0x10",
            "type": "_BYTE[16]"
          },
          {
            "name": "var_180",
            "offset": "0x60",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_170",
            "offset": "0x70",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_160",
            "offset": "0x80",
            "size": "0x10",
            "type": "_BYTE[16]"
          },
          {
            "name": "var_150",
            "offset": "0x90",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_140",
            "offset": "0xa0",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_130",
            "offset": "0xb0",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_120",
            "offset": "0xc0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_118",
            "offset": "0xc8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_110",
            "offset": "0xd0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_108",
            "offset": "0xd8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_100",
            "offset": "0xe0",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_F0",
            "offset": "0xf0",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_E0",
            "offset": "0x100",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_D8",
            "offset": "0x108",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_C8",
            "offset": "0x118",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_B8",
            "offset": "0x128",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_A8",
            "offset": "0x138",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_A0",
            "offset": "0x140",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_98",
            "offset": "0x148",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_88",
            "offset": "0x158",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_78",
            "offset": "0x168",
            "size": "0x10",
            "type": "_BYTE[16]"
          },
          {
            "name": "var_68",
            "offset": "0x178",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_58",
            "offset": "0x188",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_48",
            "offset": "0x198",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_40",
            "offset": "0x1a0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_38",
            "offset": "0x1a8",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_28",
            "offset": "0x1b8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "__saved_registers",
            "offset": "0x1e0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "__return_address",
            "offset": "0x1e8",
            "size": "0x8",
            "type": "_UNKNOWN *"
          },
          {
            "name": "arg_8",
            "offset": "0x1f8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "arg_20",
            "offset": "0x210",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "arg_28",
            "offset": "0x218",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "arg_30",
            "offset": "0x220",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "arg_38",
            "offset": "0x228",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "arg_40",
            "offset": "0x230",
            "size": "0x4",
            "type": "_DWORD"
          },
          {
            "name": "arg_48",
            "offset": "0x238",
            "size": "0x4",
            "type": "_DWORD"
          },
          {
            "name": "arg_50",
            "offset": "0x240",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "arg_58",
            "offset": "0x248",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "arg_60",
            "offset": "0x250",
            "size": "0x4",
            "type": "_DWORD"
          },
          {
            "name": "arg_68",
            "offset": "0x258",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "arg_70",
            "offset": "0x260",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "arg_78",
            "offset": "0x268",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "arg_80",
            "offset": "0x270",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "arg_88",
            "offset": "0x278",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "arg_90",
            "offset": "0x280",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "arg_98",
            "offset": "0x288",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "arg_A0",
            "offset": "0x290",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "arg_A8",
            "offset": "0x298",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "arg_B0",
            "offset": "0x2a0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "arg_B8",
            "offset": "0x2a8",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "arg_C0",
            "offset": "0x2b0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "arg_C8",
            "offset": "0x2b8",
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
            "type": "_QWORD *"
          },
          {
            "name": "arg2",
            "type": "_QWORD *"
          },
          {
            "name": "arg3",
            "type": "const char *"
          },
          {
            "name": "arg4",
            "type": "const char *"
          },
          {
            "name": "arg5",
            "type": "__int64"
          },
          {
            "name": "arg6",
            "type": "_QWORD *"
          },
          {
            "name": "arg7",
            "type": "const char *"
          },
          {
            "name": "arg8",
            "type": "unsigned int"
          },
          {
            "name": "arg9",
            "type": "unsigned int"
          },
          {
            "name": "arg10",
            "type": "const char *"
          },
          {
            "name": "arg11",
            "type": "unsigned __int8"
          },
          {
            "name": "arg12",
            "type": "unsigned int"
          },
          {
            "name": "arg13",
            "type": "char"
          },
          {
            "name": "arg14",
            "type": "__int64"
          },
          {
            "name": "arg15",
            "type": "const char *"
          },
          {
            "name": "arg16",
            "type": "const char *"
          },
          {
            "name": "arg17",
            "type": "unsigned __int8"
          },
          {
            "name": "arg18",
            "type": "__int64"
          },
          {
            "name": "arg19",
            "type": "const char *"
          },
          {
            "name": "arg20",
            "type": "const char *"
          },
          {
            "name": "arg21",
            "type": "const char *"
          },
          {
            "name": "arg22",
            "type": "__int64"
          },
          {
            "name": "arg23",
            "type": "unsigned __int8"
          },
          {
            "name": "arg24",
            "type": "__int64"
          },
          {
            "name": "arg25",
            "type": "__int64"
          }
        ]
      },
      "instruction_count": 500,
      "total_instructions": null,
      "cursor": {
        "next": 1000
      }
    },
    {
      "addr": "0x140E16830",
      "asm": {
        "name": "sub_140E16830",
        "start_ea": "0x140e16830",
        "segment": ".text",
        "lines": [
          {
            "addr": "140e17752",
            "instruction": "nop"
          },
          {
            "addr": "140e17753",
            "instruction": "add rsp, 30h"
          },
          {
            "addr": "140e17757",
            "instruction": "pop rbx"
          },
          {
            "addr": "140e17758",
            "instruction": "pop rdi"
          },
          {
            "addr": "140e17759",
            "instruction": "pop rsi"
          },
          {
            "addr": "140e1775a",
            "instruction": "pop r14"
          },
          {
            "addr": "140e1775c",
            "instruction": "pop rbp"
          },
          {
            "addr": "140e1775d",
            "instruction": "retn"
          },
          {
            "addr": "140e17760",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_140E17760"
          },
          {
            "addr": "140e17765",
            "instruction": "push rbp"
          },
          {
            "addr": "140e17766",
            "instruction": "push r14"
          },
          {
            "addr": "140e17768",
            "instruction": "push rsi"
          },
          {
            "addr": "140e17769",
            "instruction": "push rdi"
          },
          {
            "addr": "140e1776a",
            "instruction": "push rbx"
          },
          {
            "addr": "140e1776b",
            "instruction": "sub rsp, 30h"
          },
          {
            "addr": "140e1776f",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "140e17776",
            "instruction": "lea rcx, [rbp+160h+var_C8]"
          },
          {
            "addr": "140e1777d",
            "instruction": "call sub_1400010E0",
            "refs": [
              {
                "addr": "0x1400010e0",
                "name": "sub_1400010E0"
              }
            ]
          },
          {
            "addr": "140e17782",
            "instruction": "nop"
          },
          {
            "addr": "140e17783",
            "instruction": "add rsp, 30h"
          },
          {
            "addr": "140e17787",
            "instruction": "pop rbx"
          },
          {
            "addr": "140e17788",
            "instruction": "pop rdi"
          },
          {
            "addr": "140e17789",
            "instruction": "pop rsi"
          },
          {
            "addr": "140e1778a",
            "instruction": "pop r14"
          },
          {
            "addr": "140e1778c",
            "instruction": "pop rbp"
          },
          {
            "addr": "140e1778d",
            "instruction": "retn"
          },
          {
            "addr": "140e17790",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_140E17790"
          },
          {
            "addr": "140e17795",
            "instruction": "push rbp"
          },
          {
            "addr": "140e17796",
            "instruction": "push r14"
          },
          {
            "addr": "140e17798",
            "instruction": "push rsi"
          },
          {
            "addr": "140e17799",
            "instruction": "push rdi"
          },
          {
            "addr": "140e1779a",
            "instruction": "push rbx"
          },
          {
            "addr": "140e1779b",
            "instruction": "sub rsp, 30h"
          },
          {
            "addr": "140e1779f",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "140e177a6",
            "instruction": "lea rcx, [rbp+160h+var_C8]"
          },
          {
            "addr": "140e177ad",
            "instruction": "call sub_1400010E0",
            "refs": [
              {
                "addr": "0x1400010e0",
                "name": "sub_1400010E0"
              }
            ]
          },
          {
            "addr": "140e177b2",
            "instruction": "nop"
          },
          {
            "addr": "140e177b3",
            "instruction": "add rsp, 30h"
          },
          {
            "addr": "140e177b7",
            "instruction": "pop rbx"
          },
          {
            "addr": "140e177b8",
            "instruction": "pop rdi"
          },
          {
            "addr": "140e177b9",
            "instruction": "pop rsi"
          },
          {
            "addr": "140e177ba",
            "instruction": "pop r14"
          },
          {
            "addr": "140e177bc",
            "instruction": "pop rbp"
          },
          {
            "addr": "140e177bd",
            "instruction": "retn"
          },
          {
            "addr": "140e177c0",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_140E177C0"
          },
          {
            "addr": "140e177c5",
            "instruction": "push rbp"
          },
          {
            "addr": "140e177c6",
            "instruction": "push r14"
          },
          {
            "addr": "140e177c8",
            "instruction": "push rsi"
          },
          {
            "addr": "140e177c9",
            "instruction": "push rdi"
          },
          {
            "addr": "140e177ca",
            "instruction": "push rbx"
          },
          {
            "addr": "140e177cb",
            "instruction": "sub rsp, 30h"
          },
          {
            "addr": "140e177cf",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "140e177d6",
            "instruction": "lea rcx, [rbp+160h+var_C8]"
          },
          {
            "addr": "140e177dd",
            "instruction": "call sub_1400010E0",
            "refs": [
              {
                "addr": "0x1400010e0",
                "name": "sub_1400010E0"
              }
            ]
          },
          {
            "addr": "140e177e2",
            "instruction": "nop"
          },
          {
            "addr": "140e177e3",
            "instruction": "add rsp, 30h"
          },
          {
            "addr": "140e177e7",
            "instruction": "pop rbx"
          },
          {
            "addr": "140e177e8",
            "instruction": "pop rdi"
          },
          {
            "addr": "140e177e9",
            "instruction": "pop rsi"
          },
          {
            "addr": "140e177ea",
            "instruction": "pop r14"
          },
          {
            "addr": "140e177ec",
            "instruction": "pop rbp"
          },
          {
            "addr": "140e177ed",
            "instruction": "retn"
          },
          {
            "addr": "140e177f0",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_140E177F0"
          },
          {
            "addr": "140e177f5",
            "instruction": "push rbp"
          },
          {
            "addr": "140e177f6",
            "instruction": "push r14"
          },
          {
            "addr": "140e177f8",
            "instruction": "push rsi"
          },
          {
            "addr": "140e177f9",
            "instruction": "push rdi"
          },
          {
            "addr": "140e177fa",
            "instruction": "push rbx"
          },
          {
            "addr": "140e177fb",
            "instruction": "sub rsp, 30h"
          },
          {
            "addr": "140e177ff",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "140e17806",
            "instruction": "lea rcx, [rbp+160h+var_C8]"
          },
          {
            "addr": "140e1780d",
            "instruction": "call sub_1400010E0",
            "refs": [
              {
                "addr": "0x1400010e0",
                "name": "sub_1400010E0"
              }
            ]
          },
          {
            "addr": "140e17812",
            "instruction": "nop"
          },
          {
            "addr": "140e17813",
            "instruction": "add rsp, 30h"
          },
          {
            "addr": "140e17817",
            "instruction": "pop rbx"
          },
          {
            "addr": "140e17818",
            "instruction": "pop rdi"
          },
          {
            "addr": "140e17819",
            "instruction": "pop rsi"
          },
          {
            "addr": "140e1781a",
            "instruction": "pop r14"
          },
          {
            "addr": "140e1781c",
            "instruction": "pop rbp"
          },
          {
            "addr": "140e1781d",
            "instruction": "retn"
          },
          {
            "addr": "140e17820",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_140E17820"
          },
          {
            "addr": "140e17825",
            "instruction": "push rbp"
          },
          {
            "addr": "140e17826",
            "instruction": "push r14"
          },
          {
            "addr": "140e17828",
            "instruction": "push rsi"
          },
          {
            "addr": "140e17829",
            "instruction": "push rdi"
          },
          {
            "addr": "140e1782a",
            "instruction": "push rbx"
          },
          {
            "addr": "140e1782b",
            "instruction": "sub rsp, 30h"
          },
          {
            "addr": "140e1782f",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "140e17836",
            "instruction": "lea rcx, [rbp+160h+var_C8]"
          },
          {
            "addr": "140e1783d",
            "instruction": "call sub_1400010E0",
            "refs": [
              {
                "addr": "0x1400010e0",
                "name": "sub_1400010E0"
              }
            ]
          },
          {
            "addr": "140e17842",
            "instruction": "nop"
          },
          {
            "addr": "140e17843",
            "instruction": "add rsp, 30h"
          },
          {
            "addr": "140e17847",
            "instruction": "pop rbx"
          },
          {
            "addr": "140e17848",
            "instruction": "pop rdi"
          },
          {
            "addr": "140e17849",
            "instruction": "pop rsi"
          },
          {
            "addr": "140e1784a",
            "instruction": "pop r14"
          },
          {
            "addr": "140e1784c",
            "instruction": "pop rbp"
          },
          {
            "addr": "140e1784d",
            "instruction": "retn"
          },
          {
            "addr": "140e17850",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_140E17850"
          },
          {
            "addr": "140e17855",
            "instruction": "push rbp"
          },
          {
            "addr": "140e17856",
            "instruction": "push r14"
          },
          {
            "addr": "140e17858",
            "instruction": "push rsi"
          },
          {
            "addr": "140e17859",
            "instruction": "push rdi"
          },
          {
            "addr": "140e1785a",
            "instruction": "push rbx"
          },
          {
            "addr": "140e1785b",
            "instruction": "sub rsp, 30h"
          },
          {
            "addr": "140e1785f",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "140e17866",
            "instruction": "lea rcx, [rbp+160h+var_C8]"
          },
          {
            "addr": "140e1786d",
            "instruction": "call sub_1400010E0",
            "refs": [
              {
                "addr": "0x1400010e0",
                "name": "sub_1400010E0"
              }
            ]
          },
          {
            "addr": "140e17872",
            "instruction": "nop"
          },
          {
            "addr": "140e17873",
            "instruction": "add rsp, 30h"
          },
          {
            "addr": "140e17877",
            "instruction": "pop rbx"
          },
          {
            "addr": "140e17878",
            "instruction": "pop rdi"
          },
          {
            "addr": "140e17879",
            "instruction": "pop rsi"
          },
          {
            "addr": "140e1787a",
            "instruction": "pop r14"
          },
          {
            "addr": "140e1787c",
            "instruction": "pop rbp"
          },
          {
            "addr": "140e1787d",
            "instruction": "retn"
          },
          {
            "addr": "140e17880",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_140E17880"
          },
          {
            "addr": "140e17885",
            "instruction": "push rbp"
          },
          {
            "addr": "140e17886",
            "instruction": "push r14"
          },
          {
            "addr": "140e17888",
            "instruction": "push rsi"
          },
          {
            "addr": "140e17889",
            "instruction": "push rdi"
          },
          {
            "addr": "140e1788a",
            "instruction": "push rbx"
          },
          {
            "addr": "140e1788b",
            "instruction": "sub rsp, 30h"
          },
          {
            "addr": "140e1788f",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "140e17896",
            "instruction": "lea rcx, [rbp+160h+var_C8]"
          },
          {
            "addr": "140e1789d",
            "instruction": "call sub_1400010E0",
            "refs": [
              {
                "addr": "0x1400010e0",
                "name": "sub_1400010E0"
              }
            ]
          },
          {
            "addr": "140e178a2",
            "instruction": "nop"
          },
          {
            "addr": "140e178a3",
            "instruction": "add rsp, 30h"
          },
          {
            "addr": "140e178a7",
            "instruction": "pop rbx"
          },
          {
            "addr": "140e178a8",
            "instruction": "pop rdi"
          },
          {
            "addr": "140e178a9",
            "instruction": "pop rsi"
          },
          {
            "addr": "140e178aa",
            "instruction": "pop r14"
          },
          {
            "addr": "140e178ac",
            "instruction": "pop rbp"
          },
          {
            "addr": "140e178ad",
            "instruction": "retn"
          },
          {
            "addr": "140e178b0",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_140E178B0"
          },
          {
            "addr": "140e178b5",
            "instruction": "push rbp"
          },
          {
            "addr": "140e178b6",
            "instruction": "push r14"
          },
          {
            "addr": "140e178b8",
            "instruction": "push rsi"
          },
          {
            "addr": "140e178b9",
            "instruction": "push rdi"
          },
          {
            "addr": "140e178ba",
            "instruction": "push rbx"
          },
          {
            "addr": "140e178bb",
            "instruction": "sub rsp, 30h"
          },
          {
            "addr": "140e178bf",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "140e178c6",
            "instruction": "lea rcx, [rbp+160h+var_C8]"
          },
          {
            "addr": "140e178cd",
            "instruction": "call sub_1400010E0",
            "refs": [
              {
                "addr": "0x1400010e0",
                "name": "sub_1400010E0"
              }
            ]
          },
          {
            "addr": "140e178d2",
            "instruction": "nop"
          },
          {
            "addr": "140e178d3",
            "instruction": "add rsp, 30h"
          },
          {
            "addr": "140e178d7",
            "instruction": "pop rbx"
          },
          {
            "addr": "140e178d8",
            "instruction": "pop rdi"
          },
          {
            "addr": "140e178d9",
            "instruction": "pop rsi"
          },
          {
            "addr": "140e178da",
            "instruction": "pop r14"
          },
          {
            "addr": "140e178dc",
            "instruction": "pop rbp"
          },
          {
            "addr": "140e178dd",
            "instruction": "retn"
          },
          {
            "addr": "140e178e0",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_140E178E0"
          },
          {
            "addr": "140e178e5",
            "instruction": "push rbp"
          },
          {
            "addr": "140e178e6",
            "instruction": "push r14"
          },
          {
            "addr": "140e178e8",
            "instruction": "push rsi"
          },
          {
            "addr": "140e178e9",
            "instruction": "push rdi"
          },
          {
            "addr": "140e178ea",
            "instruction": "push rbx"
          },
          {
            "addr": "140e178eb",
            "instruction": "sub rsp, 30h"
          },
          {
            "addr": "140e178ef",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "140e178f6",
            "instruction": "lea rcx, [rbp+160h+var_C8]"
          },
          {
            "addr": "140e178fd",
            "instruction": "call sub_1400010E0",
            "refs": [
              {
                "addr": "0x1400010e0",
                "name": "sub_1400010E0"
              }
            ]
          },
          {
            "addr": "140e17902",
            "instruction": "nop"
          },
          {
            "addr": "140e17903",
            "instruction": "add rsp, 30h"
          },
          {
            "addr": "140e17907",
            "instruction": "pop rbx"
          },
          {
            "addr": "140e17908",
            "instruction": "pop rdi"
          },
          {
            "addr": "140e17909",
            "instruction": "pop rsi"
          },
          {
            "addr": "140e1790a",
            "instruction": "pop r14"
          },
          {
            "addr": "140e1790c",
            "instruction": "pop rbp"
          },
          {
            "addr": "140e1790d",
            "instruction": "retn"
          },
          {
            "addr": "140e17910",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_140E17910"
          },
          {
            "addr": "140e17915",
            "instruction": "push rbp"
          },
          {
            "addr": "140e17916",
            "instruction": "push r14"
          },
          {
            "addr": "140e17918",
            "instruction": "push rsi"
          },
          {
            "addr": "140e17919",
            "instruction": "push rdi"
          },
          {
            "addr": "140e1791a",
            "instruction": "push rbx"
          },
          {
            "addr": "140e1791b",
            "instruction": "sub rsp, 30h"
          },
          {
            "addr": "140e1791f",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "140e17926",
            "instruction": "lea rcx, [rbp+160h+var_C8]"
          },
          {
            "addr": "140e1792d",
            "instruction": "call sub_1400010E0",
            "refs": [
              {
                "addr": "0x1400010e0",
                "name": "sub_1400010E0"
              }
            ]
          },
          {
            "addr": "140e17932",
            "instruction": "nop"
          },
          {
            "addr": "140e17933",
            "instruction": "add rsp, 30h"
          },
          {
            "addr": "140e17937",
            "instruction": "pop rbx"
          },
          {
            "addr": "140e17938",
            "instruction": "pop rdi"
          },
          {
            "addr": "140e17939",
            "instruction": "pop rsi"
          },
          {
            "addr": "140e1793a",
            "instruction": "pop r14"
          },
          {
            "addr": "140e1793c",
            "instruction": "pop rbp"
          },
          {
            "addr": "140e1793d",
            "instruction": "retn"
          },
          {
            "addr": "140e17940",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_140E17940"
          },
          {
            "addr": "140e17945",
            "instruction": "push rbp"
          },
          {
            "addr": "140e17946",
            "instruction": "push r14"
          },
          {
            "addr": "140e17948",
            "instruction": "push rsi"
          },
          {
            "addr": "140e17949",
            "instruction": "push rdi"
          },
          {
            "addr": "140e1794a",
            "instruction": "push rbx"
          },
          {
            "addr": "140e1794b",
            "instruction": "sub rsp, 30h"
          },
          {
            "addr": "140e1794f",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "140e17956",
            "instruction": "lea rcx, [rbp+160h+var_C8]"
          },
          {
            "addr": "140e1795d",
            "instruction": "call sub_1400010E0",
            "refs": [
              {
                "addr": "0x1400010e0",
                "name": "sub_1400010E0"
              }
            ]
          },
          {
            "addr": "140e17962",
            "instruction": "nop"
          },
          {
            "addr": "140e17963",
            "instruction": "add rsp, 30h"
          },
          {
            "addr": "140e17967",
            "instruction": "pop rbx"
          },
          {
            "addr": "140e17968",
            "instruction": "pop rdi"
          },
          {
            "addr": "140e17969",
            "instruction": "pop rsi"
          },
          {
            "addr": "140e1796a",
            "instruction": "pop r14"
          },
          {
            "addr": "140e1796c",
            "instruction": "pop rbp"
          },
          {
            "addr": "140e1796d",
            "instruction": "retn"
          },
          {
            "addr": "140e17970",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_140E17970"
          },
          {
            "addr": "140e17975",
            "instruction": "push rbp"
          },
          {
            "addr": "140e17976",
            "instruction": "push r14"
          },
          {
            "addr": "140e17978",
            "instruction": "push rsi"
          },
          {
            "addr": "140e17979",
            "instruction": "push rdi"
          },
          {
            "addr": "140e1797a",
            "instruction": "push rbx"
          },
          {
            "addr": "140e1797b",
            "instruction": "sub rsp, 30h"
          },
          {
            "addr": "140e1797f",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "140e17986",
            "instruction": "lea rcx, [rbp+160h+var_C8]"
          },
          {
            "addr": "140e1798d",
            "instruction": "call sub_1400010E0",
            "refs": [
              {
                "addr": "0x1400010e0",
                "name": "sub_1400010E0"
              }
            ]
          },
          {
            "addr": "140e17992",
            "instruction": "nop"
          },
          {
            "addr": "140e17993",
            "instruction": "add rsp, 30h"
          },
          {
            "addr": "140e17997",
            "instruction": "pop rbx"
          },
          {
            "addr": "140e17998",
            "instruction": "pop rdi"
          },
          {
            "addr": "140e17999",
            "instruction": "pop rsi"
          },
          {
            "addr": "140e1799a",
            "instruction": "pop r14"
          },
          {
            "addr": "140e1799c",
            "instruction": "pop rbp"
          },
          {
            "addr": "140e1799d",
            "instruction": "retn"
          },
          {
            "addr": "140e179a0",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_140E179A0"
          },
          {
            "addr": "140e179a5",
            "instruction": "push rbp"
          },
          {
            "addr": "140e179a6",
            "instruction": "push r14"
          },
          {
            "addr": "140e179a8",
            "instruction": "push rsi"
          },
          {
            "addr": "140e179a9",
            "instruction": "push rdi"
          },
          {
            "addr": "140e179aa",
            "instruction": "push rbx"
          },
          {
            "addr": "140e179ab",
            "instruction": "sub rsp, 30h"
          },
          {
            "addr": "140e179af",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "140e179b6",
            "instruction": "cmp [rbp+160h+var_48], 1"
          },
          {
            "addr": "140e179bd",
            "instruction": "jnz short loc_140E179CC",
            "refs": [
              {
                "addr": "0x140e179cc",
                "name": "loc_140E179CC"
              }
            ]
          },
          {
            "addr": "140e179bf",
            "instruction": "lea rcx, [rbp+160h+var_C8]"
          },
          {
            "addr": "140e179c6",
            "instruction": "call sub_140E48E90",
            "refs": [
              {
                "addr": "0x140e48e90",
                "name": "sub_140E48E90"
              }
            ]
          },
          {
            "addr": "140e179cb",
            "instruction": "nop"
          },
          {
            "addr": "140e179cc",
            "instruction": "add rsp, 30h",
            "label": "loc_140E179CC"
          },
          {
            "addr": "140e179d0",
            "instruction": "pop rbx"
          },
          {
            "addr": "140e179d1",
            "instruction": "pop rdi"
          },
          {
            "addr": "140e179d2",
            "instruction": "pop rsi"
          },
          {
            "addr": "140e179d3",
            "instruction": "pop r14"
          },
          {
            "addr": "140e179d5",
            "instruction": "pop rbp"
          },
          {
            "addr": "140e179d6",
            "instruction": "retn"
          },
          {
            "addr": "140e179e0",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_140E179E0"
          },
          {
            "addr": "140e179e5",
            "instruction": "push rbp"
          },
          {
            "addr": "140e179e6",
            "instruction": "push r14"
          },
          {
            "addr": "140e179e8",
            "instruction": "push rsi"
          },
          {
            "addr": "140e179e9",
            "instruction": "push rdi"
          },
          {
            "addr": "140e179ea",
            "instruction": "push rbx"
          },
          {
            "addr": "140e179eb",
            "instruction": "sub rsp, 30h"
          },
          {
            "addr": "140e179ef",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "140e179f6",
            "instruction": "lea rcx, [rbp+160h+var_38]"
          },
          {
            "addr": "140e179fd",
            "instruction": "call sub_1400010E0",
            "refs": [
              {
                "addr": "0x1400010e0",
                "name": "sub_1400010E0"
              }
            ]
          },
          {
            "addr": "140e17a02",
            "instruction": "nop"
          },
          {
            "addr": "140e17a03",
            "instruction": "add rsp, 30h"
          },
          {
            "addr": "140e17a07",
            "instruction": "pop rbx"
          },
          {
            "addr": "140e17a08",
            "instruction": "pop rdi"
          },
          {
            "addr": "140e17a09",
            "instruction": "pop rsi"
          },
          {
            "addr": "140e17a0a",
            "instruction": "pop r14"
          },
          {
            "addr": "140e17a0c",
            "instruction": "pop rbp"
          },
          {
            "addr": "140e17a0d",
            "instruction": "retn"
          },
          {
            "addr": "140e17a10",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_140E17A10"
          },
          {
            "addr": "140e17a15",
            "instruction": "push rbp"
          },
          {
            "addr": "140e17a16",
            "instruction": "push r14"
          },
          {
            "addr": "140e17a18",
            "instruction": "push rsi"
          },
          {
            "addr": "140e17a19",
            "instruction": "push rdi"
          },
          {
            "addr": "140e17a1a",
            "instruction": "push rbx"
          },
          {
            "addr": "140e17a1b",
            "instruction": "sub rsp, 30h"
          },
          {
            "addr": "140e17a1f",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "140e17a26",
            "instruction": "lea rcx, [rbp+160h+var_100]"
          },
          {
            "addr": "140e17a2a",
            "instruction": "call sub_1400010E0",
            "refs": [
              {
                "addr": "0x1400010e0",
                "name": "sub_1400010E0"
              }
            ]
          },
          {
            "addr": "140e17a2f",
            "instruction": "nop"
          },
          {
            "addr": "140e17a30",
            "instruction": "add rsp, 30h"
          },
          {
            "addr": "140e17a34",
            "instruction": "pop rbx"
          },
          {
            "addr": "140e17a35",
            "instruction": "pop rdi"
          },
          {
            "addr": "140e17a36",
            "instruction": "pop rsi"
          },
          {
            "addr": "140e17a37",
            "instruction": "pop r14"
          },
          {
            "addr": "140e17a39",
            "instruction": "pop rbp"
          },
          {
            "addr": "140e17a3a",
            "instruction": "retn"
          },
          {
            "addr": "140e17a40",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_140E17A40"
          },
          {
            "addr": "140e17a45",
            "instruction": "push rbp"
          },
          {
            "addr": "140e17a46",
            "instruction": "push r14"
          },
          {
            "addr": "140e17a48",
            "instruction": "push rsi"
          },
          {
            "addr": "140e17a49",
            "instruction": "push rdi"
          },
          {
            "addr": "140e17a4a",
            "instruction": "push rbx"
          },
          {
            "addr": "140e17a4b",
            "instruction": "sub rsp, 30h"
          },
          {
            "addr": "140e17a4f",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "140e17a56",
            "instruction": "mov rcx, [rbp+160h+var_40]"
          },
          {
            "addr": "140e17a5d",
            "instruction": "call sub_1408AD9E0",
            "refs": [
              {
                "addr": "0x1408ad9e0",
                "name": "sub_1408AD9E0"
              }
            ]
          },
          {
            "addr": "140e17a62",
            "instruction": "mov rax, [rbp+160h+arg_70]"
          },
          {
            "addr": "140e17a69",
            "instruction": "cmp byte ptr [rax+80h], 1"
          },
          {
            "addr": "140e17a70",
            "instruction": "jnz short loc_140E17A7E",
            "refs": [
              {
                "addr": "0x140e17a7e",
                "name": "loc_140E17A7E"
              }
            ]
          },
          {
            "addr": "140e17a72",
            "instruction": "mov rcx, [rbp+160h+arg_70]"
          },
          {
            "addr": "140e17a79",
            "instruction": "call sub_140E48E90",
            "refs": [
              {
                "addr": "0x140e48e90",
                "name": "sub_140E48E90"
              }
            ]
          },
          {
            "addr": "140e17a7e",
            "instruction": "mov rcx, [rbp+160h+arg_78]",
            "label": "loc_140E17A7E"
          },
          {
            "addr": "140e17a85",
            "instruction": "call sub_14002AF30",
            "refs": [
              {
                "addr": "0x14002af30",
                "name": "sub_14002AF30"
              }
            ]
          },
          {
            "addr": "140e17a8a",
            "instruction": "mov rcx, [rbp+160h+arg_80]"
          },
          {
            "addr": "140e17a91",
            "instruction": "call sub_14002AF30",
            "refs": [
              {
                "addr": "0x14002af30",
                "name": "sub_14002AF30"
              }
            ]
          },
          {
            "addr": "140e17a96",
            "instruction": "nop"
          },
          {
            "addr": "140e17a97",
            "instruction": "add rsp, 30h"
          },
          {
            "addr": "140e17a9b",
            "instruction": "pop rbx"
          },
          {
            "addr": "140e17a9c",
            "instruction": "pop rdi"
          },
          {
            "addr": "140e17a9d",
            "instruction": "pop rsi"
          },
          {
            "addr": "140e17a9e",
            "instruction": "pop r14"
          },
          {
            "addr": "140e17aa0",
            "instruction": "pop rbp"
          },
          {
            "addr": "140e17aa1",
            "instruction": "retn"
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
            "name": "var_1B0",
            "offset": "0x30",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_1A0",
            "offset": "0x40",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_190",
            "offset": "0x50",
            "size": "0x10",
            "type": "_BYTE[16]"
          },
          {
            "name": "var_180",
            "offset": "0x60",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_170",
            "offset": "0x70",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_160",
            "offset": "0x80",
            "size": "0x10",
            "type": "_BYTE[16]"
          },
          {
            "name": "var_150",
            "offset": "0x90",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_140",
            "offset": "0xa0",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_130",
            "offset": "0xb0",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_120",
            "offset": "0xc0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_118",
            "offset": "0xc8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_110",
            "offset": "0xd0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_108",
            "offset": "0xd8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_100",
            "offset": "0xe0",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_F0",
            "offset": "0xf0",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_E0",
            "offset": "0x100",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_D8",
            "offset": "0x108",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_C8",
            "offset": "0x118",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_B8",
            "offset": "0x128",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_A8",
            "offset": "0x138",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_A0",
            "offset": "0x140",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_98",
            "offset": "0x148",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_88",
            "offset": "0x158",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_78",
            "offset": "0x168",
            "size": "0x10",
            "type": "_BYTE[16]"
          },
          {
            "name": "var_68",
            "offset": "0x178",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_58",
            "offset": "0x188",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_48",
            "offset": "0x198",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_40",
            "offset": "0x1a0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_38",
            "offset": "0x1a8",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_28",
            "offset": "0x1b8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "__saved_registers",
            "offset": "0x1e0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "__return_address",
            "offset": "0x1e8",
            "size": "0x8",
            "type": "_UNKNOWN *"
          },
          {
            "name": "arg_8",
            "offset": "0x1f8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "arg_20",
            "offset": "0x210",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "arg_28",
            "offset": "0x218",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "arg_30",
            "offset": "0x220",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "arg_38",
            "offset": "0x228",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "arg_40",
            "offset": "0x230",
            "size": "0x4",
            "type": "_DWORD"
          },
          {
            "name": "arg_48",
            "offset": "0x238",
            "size": "0x4",
            "type": "_DWORD"
          },
          {
            "name": "arg_50",
            "offset": "0x240",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "arg_58",
            "offset": "0x248",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "arg_60",
            "offset": "0x250",
            "size": "0x4",
            "type": "_DWORD"
          },
          {
            "name": "arg_68",
            "offset": "0x258",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "arg_70",
            "offset": "0x260",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "arg_78",
            "offset": "0x268",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "arg_80",
            "offset": "0x270",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "arg_88",
            "offset": "0x278",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "arg_90",
            "offset": "0x280",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "arg_98",
            "offset": "0x288",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "arg_A0",
            "offset": "0x290",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "arg_A8",
            "offset": "0x298",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "arg_B0",
            "offset": "0x2a0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "arg_B8",
            "offset": "0x2a8",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "arg_C0",
            "offset": "0x2b0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "arg_C8",
            "offset": "0x2b8",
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
            "type": "_QWORD *"
          },
          {
            "name": "arg2",
            "type": "_QWORD *"
          },
          {
            "name": "arg3",
            "type": "const char *"
          },
          {
            "name": "arg4",
            "type": "const char *"
          },
          {
            "name": "arg5",
            "type": "__int64"
          },
          {
            "name": "arg6",
            "type": "_QWORD *"
          },
          {
            "name": "arg7",
            "type": "const char *"
          },
          {
            "name": "arg8",
            "type": "unsigned int"
          },
          {
            "name": "arg9",
            "type": "unsigned int"
          },
          {
            "name": "arg10",
            "type": "const char *"
          },
          {
            "name": "arg11",
            "type": "unsigned __int8"
          },
          {
            "name": "arg12",
            "type": "unsigned int"
          },
          {
            "name": "arg13",
            "type": "char"
          },
          {
            "name": "arg14",
            "type": "__int64"
          },
          {
            "name": "arg15",
            "type": "const char *"
          },
          {
            "name": "arg16",
            "type": "const char *"
          },
          {
            "name": "arg17",
            "type": "unsigned __int8"
          },
          {
            "name": "arg18",
            "type": "__int64"
          },
          {
            "name": "arg19",
            "type": "const char *"
          },
          {
            "name": "arg20",
            "type": "const char *"
          },
          {
            "name": "arg21",
            "type": "const char *"
          },
          {
            "name": "arg22",
            "type": "__int64"
          },
          {
            "name": "arg23",
            "type": "unsigned __int8"
          },
          {
            "name": "arg24",
            "type": "__int64"
          },
          {
            "name": "arg25",
            "type": "__int64"
          }
        ]
      },
      "instruction_count": 307,
      "total_instructions": null,
      "cursor": {
        "done": true
      }
    }
  ]
}
```
