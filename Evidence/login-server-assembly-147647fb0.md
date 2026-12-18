# Complete server Login function assembly

Windows Client 26.70.i64; AMD64; session ab1c78d6. Actual page lengths, cursor advancement and final done checked.

```json
{
  "addr": "0x147647FB0",
  "pages": [
    {
      "addr": "0x147647FB0",
      "asm": {
        "name": "sub_147647FB0",
        "start_ea": "0x147647fb0",
        "segment": ".text",
        "lines": [
          {
            "addr": "147647fb0",
            "instruction": "push rbp",
            "label": "sub_147647FB0"
          },
          {
            "addr": "147647fb1",
            "instruction": "push r15"
          },
          {
            "addr": "147647fb3",
            "instruction": "push r14"
          },
          {
            "addr": "147647fb5",
            "instruction": "push r13"
          },
          {
            "addr": "147647fb7",
            "instruction": "push r12"
          },
          {
            "addr": "147647fb9",
            "instruction": "push rsi"
          },
          {
            "addr": "147647fba",
            "instruction": "push rdi"
          },
          {
            "addr": "147647fbb",
            "instruction": "push rbx"
          },
          {
            "addr": "147647fbc",
            "instruction": "sub rsp, 6E8h"
          },
          {
            "addr": "147647fc3",
            "instruction": "lea rbp, [rsp+80h]"
          },
          {
            "addr": "147647fcb",
            "instruction": "movaps [rbp+6A0h+var_50], xmm6"
          },
          {
            "addr": "147647fd2",
            "instruction": "mov [rbp+6A0h+var_58], 0FFFFFFFFFFFFFFFEh"
          },
          {
            "addr": "147647fdd",
            "instruction": "mov rdi, r9"
          },
          {
            "addr": "147647fe0",
            "instruction": "mov [rbp+6A0h+var_68], r8"
          },
          {
            "addr": "147647fe7",
            "instruction": "mov rbx, rdx"
          },
          {
            "addr": "147647fea",
            "instruction": "mov r14, rcx"
          },
          {
            "addr": "147647fed",
            "instruction": "mov rcx, [rcx+478h]"
          },
          {
            "addr": "147647ff4",
            "instruction": "mov byte ptr [rsp+720h+var_700], 0",
            "label": "loc_147647FF4"
          },
          {
            "addr": "147647ff9",
            "instruction": "lea rdx, [rbp+6A0h+var_80]"
          },
          {
            "addr": "147648000",
            "instruction": "mov r8, rbx"
          },
          {
            "addr": "147648003",
            "instruction": "call sub_140DFDE00",
            "refs": [
              {
                "addr": "0x140dfde00",
                "name": "sub_140DFDE00"
              }
            ]
          },
          {
            "addr": "147648008",
            "instruction": "nop"
          },
          {
            "addr": "147648009",
            "instruction": "mov rsi, [r14+470h]",
            "label": "loc_147648009"
          },
          {
            "addr": "147648010",
            "instruction": "mov [rbp+6A0h+Src], r14"
          },
          {
            "addr": "147648017",
            "instruction": "lea rcx, [rbp+6A0h+var_420]; void *",
            "comments": [
              "void *"
            ]
          },
          {
            "addr": "14764801e",
            "instruction": "mov r8d, 0B0h; Size",
            "comments": [
              "Size"
            ]
          },
          {
            "addr": "147648024",
            "instruction": "mov rdx, rbx; Src",
            "comments": [
              "Src"
            ]
          },
          {
            "addr": "147648027",
            "instruction": "call memcpy",
            "refs": [
              {
                "addr": "0x1500cbf30",
                "name": "memcpy"
              }
            ]
          },
          {
            "addr": "14764802c",
            "instruction": "xorps xmm0, xmm0"
          },
          {
            "addr": "14764802f",
            "instruction": "movups [rbp+6A0h+var_370], xmm0"
          },
          {
            "addr": "147648036",
            "instruction": "mov rcx, [rbp+6A0h+var_68]"
          },
          {
            "addr": "14764803d",
            "instruction": "mov rax, [rcx+8]"
          },
          {
            "addr": "147648041",
            "instruction": "test rax, rax"
          },
          {
            "addr": "147648044",
            "instruction": "jz short loc_147648050",
            "refs": [
              {
                "addr": "0x147648050",
                "name": "loc_147648050"
              }
            ]
          },
          {
            "addr": "147648046",
            "instruction": "lock inc dword ptr [rax+8]"
          },
          {
            "addr": "14764804a",
            "instruction": "mov rax, [rcx+8]"
          },
          {
            "addr": "14764804e",
            "instruction": "jmp short loc_147648052",
            "refs": [
              {
                "addr": "0x147648052",
                "name": "loc_147648052"
              }
            ]
          },
          {
            "addr": "147648050",
            "instruction": "xor eax, eax",
            "label": "loc_147648050"
          },
          {
            "addr": "147648052",
            "instruction": "mov rcx, [rcx]",
            "label": "loc_147648052"
          },
          {
            "addr": "147648055",
            "instruction": "mov qword ptr [rbp+6A0h+var_370], rcx"
          },
          {
            "addr": "14764805c",
            "instruction": "mov qword ptr [rbp+6A0h+var_370+8], rax"
          },
          {
            "addr": "147648063",
            "instruction": "lea r14, [rbp+6A0h+var_360]"
          },
          {
            "addr": "14764806a",
            "instruction": "mov rcx, r14",
            "label": "loc_14764806A"
          },
          {
            "addr": "14764806d",
            "instruction": "mov rdx, rdi"
          },
          {
            "addr": "147648070",
            "instruction": "call sub_142B85460",
            "refs": [
              {
                "addr": "0x142b85460",
                "name": "sub_142B85460"
              }
            ]
          },
          {
            "addr": "147648075",
            "instruction": "nop"
          },
          {
            "addr": "147648076",
            "instruction": "mov rdx, [rbp+6A0h+arg_20]"
          },
          {
            "addr": "14764807d",
            "instruction": "lea r15, [rbp+6A0h+var_1E0]"
          },
          {
            "addr": "147648084",
            "instruction": "mov [rbp+6A0h+var_160], 0"
          },
          {
            "addr": "14764808b",
            "instruction": "cmp byte ptr [rdx+80h], 1"
          },
          {
            "addr": "147648092",
            "instruction": "jnz short loc_1476480A4",
            "refs": [
              {
                "addr": "0x1476480a4",
                "name": "loc_1476480A4"
              }
            ]
          },
          {
            "addr": "147648094",
            "instruction": "mov rcx, r15",
            "label": "loc_147648094"
          },
          {
            "addr": "147648097",
            "instruction": "call sub_140AC0EE0",
            "refs": [
              {
                "addr": "0x140ac0ee0",
                "name": "sub_140AC0EE0"
              }
            ]
          },
          {
            "addr": "14764809c",
            "instruction": "nop"
          },
          {
            "addr": "14764809d",
            "instruction": "mov [rbp+6A0h+var_160], 1",
            "label": "loc_14764809D"
          },
          {
            "addr": "1476480a4",
            "instruction": "lea rax, aVoidCdeclServe; \"void __cdecl ServerNetworkHandler::_pro\"...",
            "label": "loc_1476480A4",
            "refs": [
              {
                "addr": "0x150ba3f6c",
                "name": "aVoidCdeclServe",
                "string": "void __cdecl ServerNetworkHandler::_processValidatedLoginPacket(const NetworkIdentifier &, std::shared_ptr<LoginPacket>, const PlayerAuthenticationInfo &, const brstd::optional<MessToken> &)"
              }
            ]
          },
          {
            "addr": "1476480ab",
            "instruction": "mov [rbp+6A0h+var_118], rax"
          },
          {
            "addr": "1476480b2",
            "instruction": "mov [rbp+6A0h+var_110], 0BEh"
          },
          {
            "addr": "1476480bd",
            "instruction": "lea rax, aDAWork1SHandhe_256; \"D:\\\\a\\\\_work\\\\1\\\\s\\\\handheld\\\\src\\\\comm\"...",
            "refs": [
              {
                "addr": "0x15085e645",
                "name": "aDAWork1SHandhe_256",
                "string": "D:\\a\\_work\\1\\s\\handheld\\src\\common\\network\\ServerNetworkHandler.cpp"
              }
            ]
          },
          {
            "addr": "1476480c4",
            "instruction": "mov [rbp+6A0h+var_108], rax"
          },
          {
            "addr": "1476480cb",
            "instruction": "mov [rbp+6A0h+var_100], 43h ; 'C'"
          },
          {
            "addr": "1476480d6",
            "instruction": "movaps xmm0, cs:xmmword_1505A5A10",
            "refs": [
              {
                "addr": "0x1505a5a10",
                "name": "xmmword_1505A5A10"
              }
            ]
          },
          {
            "addr": "1476480dd",
            "instruction": "movups [rbp+6A0h+var_F8], xmm0"
          },
          {
            "addr": "1476480e4",
            "instruction": "mov [rbp+6A0h+var_E8], 0"
          },
          {
            "addr": "1476480eb",
            "instruction": "mov [rbp+6A0h+var_E0], 0"
          },
          {
            "addr": "1476480f6",
            "instruction": "mov rdi, qword ptr [rbp+6A0h+var_80]"
          },
          {
            "addr": "1476480fd",
            "instruction": "mov rbx, qword ptr [rbp+6A0h+var_80+8]"
          },
          {
            "addr": "147648104",
            "instruction": "mov qword ptr [rbp+6A0h+var_90], rdi"
          },
          {
            "addr": "14764810b",
            "instruction": "mov qword ptr [rbp+6A0h+var_90+8], rbx"
          },
          {
            "addr": "147648112",
            "instruction": "xorps xmm6, xmm6"
          },
          {
            "addr": "147648115",
            "instruction": "movaps [rbp+6A0h+var_80], xmm6"
          },
          {
            "addr": "14764811c",
            "instruction": "lea rcx, [rbp+6A0h+var_6F8]; void *",
            "comments": [
              "void *"
            ]
          },
          {
            "addr": "147648120",
            "instruction": "lea rdx, [rbp+6A0h+Src]; Src",
            "comments": [
              "Src"
            ]
          },
          {
            "addr": "147648127",
            "instruction": "mov r8d, 0B8h; Size",
            "comments": [
              "Size"
            ]
          },
          {
            "addr": "14764812d",
            "instruction": "call memcpy",
            "refs": [
              {
                "addr": "0x1500cbf30",
                "name": "memcpy"
              }
            ]
          },
          {
            "addr": "147648132",
            "instruction": "movups xmm0, [rbp+6A0h+var_370]"
          },
          {
            "addr": "147648139",
            "instruction": "movups [rbp+6A0h+var_640], xmm0"
          },
          {
            "addr": "14764813d",
            "instruction": "lea rax, [rbp+6A0h+var_370]"
          },
          {
            "addr": "147648144",
            "instruction": "movups xmmword ptr [rax], xmm6"
          },
          {
            "addr": "147648147",
            "instruction": "lea r12, [rbp+6A0h+var_630]"
          },
          {
            "addr": "14764814b",
            "instruction": "mov rcx, r12",
            "label": "loc_14764814B"
          },
          {
            "addr": "14764814e",
            "instruction": "mov rdx, r14"
          },
          {
            "addr": "147648151",
            "instruction": "call sub_142B85460",
            "refs": [
              {
                "addr": "0x142b85460",
                "name": "sub_142B85460"
              }
            ]
          },
          {
            "addr": "147648156",
            "instruction": "nop"
          },
          {
            "addr": "147648157",
            "instruction": "lea r13, [rbp+6A0h+var_4B0]"
          },
          {
            "addr": "14764815e",
            "instruction": "mov [rbp+6A0h+var_430], 0"
          },
          {
            "addr": "147648165",
            "instruction": "cmp [rbp+6A0h+var_160], 1"
          },
          {
            "addr": "14764816c",
            "instruction": "jnz short loc_147648181",
            "refs": [
              {
                "addr": "0x147648181",
                "name": "loc_147648181"
              }
            ]
          },
          {
            "addr": "14764816e",
            "instruction": "mov rcx, r13",
            "label": "loc_14764816E"
          },
          {
            "addr": "147648171",
            "instruction": "mov rdx, r15"
          },
          {
            "addr": "147648174",
            "instruction": "call sub_140AC0EE0",
            "refs": [
              {
                "addr": "0x140ac0ee0",
                "name": "sub_140AC0EE0"
              }
            ]
          },
          {
            "addr": "147648179",
            "instruction": "nop"
          },
          {
            "addr": "14764817a",
            "instruction": "mov [rbp+6A0h+var_430], 1"
          },
          {
            "addr": "147648181",
            "instruction": "mov r14, rsi",
            "label": "loc_147648181"
          },
          {
            "addr": "147648184",
            "instruction": "mov rsi, r15"
          },
          {
            "addr": "147648187",
            "instruction": "mov [rbp+6A0h+var_150], 0"
          },
          {
            "addr": "147648192",
            "instruction": "lea rax, off_1505A6520",
            "refs": [
              {
                "addr": "0x1505a6520",
                "name": "off_1505A6520"
              }
            ]
          },
          {
            "addr": "147648199",
            "instruction": "mov [rbp+6A0h+var_158], rax"
          },
          {
            "addr": "1476481a0",
            "instruction": "mov rcx, cs:off_1538E3BF8",
            "refs": [
              {
                "addr": "0x1538e3bf8",
                "name": "off_1538E3BF8"
              }
            ]
          },
          {
            "addr": "1476481a7",
            "instruction": "mov rax, [rcx]"
          },
          {
            "addr": "1476481aa",
            "instruction": "mov rax, [rax+8]"
          },
          {
            "addr": "1476481ae",
            "instruction": "mov edx, 2D0h",
            "label": "loc_1476481AE"
          },
          {
            "addr": "1476481b3",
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
            "addr": "1476481b9",
            "instruction": "mov [rbp+6A0h+var_60], rax"
          },
          {
            "addr": "1476481c0",
            "instruction": "cmp [rbp+6A0h+var_60], 0",
            "label": "loc_1476481C0"
          },
          {
            "addr": "1476481c8",
            "instruction": "jz loc_147648493",
            "refs": [
              {
                "addr": "0x147648493",
                "name": "loc_147648493"
              }
            ]
          },
          {
            "addr": "1476481ce",
            "instruction": "lea rdx, [rbp+6A0h+var_6F8]; Src",
            "label": "loc_1476481CE",
            "comments": [
              "Src"
            ]
          },
          {
            "addr": "1476481d2",
            "instruction": "mov r8d, 0B8h; Size",
            "comments": [
              "Size"
            ]
          },
          {
            "addr": "1476481d8",
            "instruction": "mov r15, [rbp+6A0h+var_60]"
          },
          {
            "addr": "1476481df",
            "instruction": "mov rcx, r15; void *",
            "comments": [
              "void *"
            ]
          },
          {
            "addr": "1476481e2",
            "instruction": "call memcpy",
            "refs": [
              {
                "addr": "0x1500cbf30",
                "name": "memcpy"
              }
            ]
          },
          {
            "addr": "1476481e7",
            "instruction": "lea rax, [r15+0B8h]"
          },
          {
            "addr": "1476481ee",
            "instruction": "mov [rbp+6A0h+var_C8], rax"
          },
          {
            "addr": "1476481f5",
            "instruction": "mov rax, qword ptr [rbp+6A0h+var_640]"
          },
          {
            "addr": "1476481f9",
            "instruction": "mov [r15+0B8h], rax"
          },
          {
            "addr": "147648200",
            "instruction": "mov rax, qword ptr [rbp+6A0h+var_640+8]"
          },
          {
            "addr": "147648204",
            "instruction": "mov [r15+0C0h], rax"
          },
          {
            "addr": "14764820b",
            "instruction": "xorps xmm0, xmm0"
          },
          {
            "addr": "14764820e",
            "instruction": "lea rax, [rbp+6A0h+var_640]"
          },
          {
            "addr": "147648212",
            "instruction": "movups xmmword ptr [rax], xmm0"
          },
          {
            "addr": "147648215",
            "instruction": "lea rcx, [r15+0C8h]"
          },
          {
            "addr": "14764821c",
            "instruction": "mov [rbp+6A0h+var_C0], rcx",
            "label": "loc_14764821C"
          },
          {
            "addr": "147648223",
            "instruction": "mov rdx, r12"
          },
          {
            "addr": "147648226",
            "instruction": "call sub_142B85460",
            "refs": [
              {
                "addr": "0x142b85460",
                "name": "sub_142B85460"
              }
            ]
          },
          {
            "addr": "14764822b",
            "instruction": "nop"
          },
          {
            "addr": "14764822c",
            "instruction": "mov rax, [rbp+6A0h+var_60]"
          },
          {
            "addr": "147648233",
            "instruction": "mov byte ptr [rax+2C8h], 0"
          },
          {
            "addr": "14764823a",
            "instruction": "cmp [rbp+6A0h+var_430], 1"
          },
          {
            "addr": "147648241",
            "instruction": "mov r15, rsi"
          },
          {
            "addr": "147648244",
            "instruction": "jnz short loc_14764826E",
            "refs": [
              {
                "addr": "0x14764826e",
                "name": "loc_14764826E"
              }
            ]
          },
          {
            "addr": "147648246",
            "instruction": "mov rcx, rax"
          },
          {
            "addr": "147648249",
            "instruction": "add rcx, 248h"
          },
          {
            "addr": "147648250",
            "instruction": "mov [rbp+6A0h+var_B8], rcx",
            "label": "loc_147648250"
          },
          {
            "addr": "147648257",
            "instruction": "mov rdx, r13"
          },
          {
            "addr": "14764825a",
            "instruction": "call sub_140AC0EE0",
            "refs": [
              {
                "addr": "0x140ac0ee0",
                "name": "sub_140AC0EE0"
              }
            ]
          },
          {
            "addr": "14764825f",
            "instruction": "nop"
          },
          {
            "addr": "147648260",
            "instruction": "mov rax, [rbp+6A0h+var_60]"
          },
          {
            "addr": "147648267",
            "instruction": "mov byte ptr [rax+2C8h], 1"
          },
          {
            "addr": "14764826e",
            "instruction": "mov [rbp+6A0h+var_150], rax",
            "label": "loc_14764826E"
          },
          {
            "addr": "147648275",
            "instruction": "mov [rbp+6A0h+var_D8], rdi"
          },
          {
            "addr": "14764827c",
            "instruction": "mov [rbp+6A0h+var_D0], rbx"
          },
          {
            "addr": "147648283",
            "instruction": "movaps [rbp+6A0h+var_90], xmm6"
          },
          {
            "addr": "14764828a",
            "instruction": "lea rax, [rbp+6A0h+var_158]",
            "label": "loc_14764828A"
          },
          {
            "addr": "147648291",
            "instruction": "mov [rsp+720h+var_700], rax"
          },
          {
            "addr": "147648296",
            "instruction": "lea rcx, [rbp+6A0h+var_A0]"
          },
          {
            "addr": "14764829d",
            "instruction": "lea r8, [rbp+6A0h+var_118]"
          },
          {
            "addr": "1476482a4",
            "instruction": "lea r9, [rbp+6A0h+var_D8]"
          },
          {
            "addr": "1476482ab",
            "instruction": "mov rdx, r14"
          },
          {
            "addr": "1476482ae",
            "instruction": "call sub_147671380",
            "refs": [
              {
                "addr": "0x147671380",
                "name": "sub_147671380"
              }
            ]
          },
          {
            "addr": "1476482b3",
            "instruction": "nop"
          },
          {
            "addr": "1476482b4",
            "instruction": "movaps [rbp+6A0h+var_B0], xmm6"
          },
          {
            "addr": "1476482bb",
            "instruction": "mov rax, [rbp+6A0h+var_98]"
          },
          {
            "addr": "1476482c2",
            "instruction": "test rax, rax"
          },
          {
            "addr": "1476482c5",
            "instruction": "jz short loc_1476482D4",
            "refs": [
              {
                "addr": "0x1476482d4",
                "name": "loc_1476482D4"
              }
            ]
          },
          {
            "addr": "1476482c7",
            "instruction": "lock inc dword ptr [rax+8]"
          },
          {
            "addr": "1476482cb",
            "instruction": "mov rdi, [rbp+6A0h+var_98]"
          },
          {
            "addr": "1476482d2",
            "instruction": "jmp short loc_1476482D6",
            "refs": [
              {
                "addr": "0x1476482d6",
                "name": "loc_1476482D6"
              }
            ]
          },
          {
            "addr": "1476482d4",
            "instruction": "xor edi, edi",
            "label": "loc_1476482D4"
          },
          {
            "addr": "1476482d6",
            "instruction": "mov rax, [rbp+6A0h+var_A0]",
            "label": "loc_1476482D6"
          },
          {
            "addr": "1476482dd",
            "instruction": "mov qword ptr [rbp+6A0h+var_B0], rax"
          },
          {
            "addr": "1476482e4",
            "instruction": "mov qword ptr [rbp+6A0h+var_B0+8], rdi"
          },
          {
            "addr": "1476482eb",
            "instruction": "lea rdx, [rbp+6A0h+var_B0]",
            "label": "loc_1476482EB"
          },
          {
            "addr": "1476482f2",
            "instruction": "mov rcx, r14"
          },
          {
            "addr": "1476482f5",
            "instruction": "call sub_14110A7C0",
            "refs": [
              {
                "addr": "0x14110a7c0",
                "name": "sub_14110A7C0"
              }
            ]
          },
          {
            "addr": "1476482fa",
            "instruction": "nop"
          },
          {
            "addr": "1476482fb",
            "instruction": "cmp [rbp+6A0h+var_430], 1",
            "label": "loc_1476482FB"
          },
          {
            "addr": "147648302",
            "instruction": "jnz short loc_14764830C",
            "refs": [
              {
                "addr": "0x14764830c",
                "name": "loc_14764830C"
              }
            ]
          },
          {
            "addr": "147648304",
            "instruction": "mov rcx, r13"
          },
          {
            "addr": "147648307",
            "instruction": "call sub_140923AA0",
            "refs": [
              {
                "addr": "0x140923aa0",
                "name": "sub_140923AA0"
              }
            ]
          },
          {
            "addr": "14764830c",
            "instruction": "mov rcx, r12",
            "label": "loc_14764830C"
          },
          {
            "addr": "14764830f",
            "instruction": "call sub_141360D00",
            "refs": [
              {
                "addr": "0x141360d00",
                "name": "sub_141360D00"
              }
            ]
          },
          {
            "addr": "147648314",
            "instruction": "mov rsi, qword ptr [rbp+6A0h+var_640+8]"
          },
          {
            "addr": "147648318",
            "instruction": "test rsi, rsi"
          },
          {
            "addr": "14764831b",
            "instruction": "jz short loc_147648348",
            "refs": [
              {
                "addr": "0x147648348",
                "name": "loc_147648348"
              }
            ]
          },
          {
            "addr": "14764831d",
            "instruction": "lock dec dword ptr [rsi+8]"
          },
          {
            "addr": "147648321",
            "instruction": "jnz short loc_147648348",
            "refs": [
              {
                "addr": "0x147648348",
                "name": "loc_147648348"
              }
            ]
          },
          {
            "addr": "147648323",
            "instruction": "mov rax, [rsi]"
          },
          {
            "addr": "147648326",
            "instruction": "mov rax, [rax]"
          },
          {
            "addr": "147648329",
            "instruction": "mov rcx, rsi"
          },
          {
            "addr": "14764832c",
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
            "addr": "147648332",
            "instruction": "lock dec dword ptr [rsi+0Ch]"
          },
          {
            "addr": "147648336",
            "instruction": "jnz short loc_147648348",
            "refs": [
              {
                "addr": "0x147648348",
                "name": "loc_147648348"
              }
            ]
          },
          {
            "addr": "147648338",
            "instruction": "mov rax, [rsi]"
          },
          {
            "addr": "14764833b",
            "instruction": "mov rax, [rax+8]"
          },
          {
            "addr": "14764833f",
            "instruction": "mov rcx, rsi"
          },
          {
            "addr": "147648342",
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
            "addr": "147648348",
            "instruction": "mov rsi, qword ptr [rbp+6A0h+var_90+8]",
            "label": "loc_147648348"
          },
          {
            "addr": "14764834f",
            "instruction": "test rsi, rsi"
          },
          {
            "addr": "147648352",
            "instruction": "lea rbx, [rbp+6A0h+var_360]"
          },
          {
            "addr": "147648359",
            "instruction": "jz short loc_147648386",
            "refs": [
              {
                "addr": "0x147648386",
                "name": "loc_147648386"
              }
            ]
          },
          {
            "addr": "14764835b",
            "instruction": "lock dec dword ptr [rsi+8]"
          },
          {
            "addr": "14764835f",
            "instruction": "jnz short loc_147648386",
            "refs": [
              {
                "addr": "0x147648386",
                "name": "loc_147648386"
              }
            ]
          },
          {
            "addr": "147648361",
            "instruction": "mov rax, [rsi]"
          },
          {
            "addr": "147648364",
            "instruction": "mov rax, [rax]"
          },
          {
            "addr": "147648367",
            "instruction": "mov rcx, rsi"
          },
          {
            "addr": "14764836a",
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
            "addr": "147648370",
            "instruction": "lock dec dword ptr [rsi+0Ch]"
          },
          {
            "addr": "147648374",
            "instruction": "jnz short loc_147648386",
            "refs": [
              {
                "addr": "0x147648386",
                "name": "loc_147648386"
              }
            ]
          },
          {
            "addr": "147648376",
            "instruction": "mov rax, [rsi]"
          },
          {
            "addr": "147648379",
            "instruction": "mov rax, [rax+8]"
          },
          {
            "addr": "14764837d",
            "instruction": "mov rcx, rsi"
          },
          {
            "addr": "147648380",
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
            "addr": "147648386",
            "instruction": "test rdi, rdi",
            "label": "loc_147648386"
          },
          {
            "addr": "147648389",
            "instruction": "jz short loc_1476483B6",
            "refs": [
              {
                "addr": "0x1476483b6",
                "name": "loc_1476483B6"
              }
            ]
          },
          {
            "addr": "14764838b",
            "instruction": "lock dec dword ptr [rdi+8]"
          },
          {
            "addr": "14764838f",
            "instruction": "jnz short loc_1476483B6",
            "refs": [
              {
                "addr": "0x1476483b6",
                "name": "loc_1476483B6"
              }
            ]
          },
          {
            "addr": "147648391",
            "instruction": "mov rax, [rdi]"
          },
          {
            "addr": "147648394",
            "instruction": "mov rax, [rax]"
          },
          {
            "addr": "147648397",
            "instruction": "mov rcx, rdi"
          },
          {
            "addr": "14764839a",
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
            "addr": "1476483a0",
            "instruction": "lock dec dword ptr [rdi+0Ch]"
          },
          {
            "addr": "1476483a4",
            "instruction": "jnz short loc_1476483B6",
            "refs": [
              {
                "addr": "0x1476483b6",
                "name": "loc_1476483B6"
              }
            ]
          },
          {
            "addr": "1476483a6",
            "instruction": "mov rax, [rdi]"
          },
          {
            "addr": "1476483a9",
            "instruction": "mov rax, [rax+8]"
          },
          {
            "addr": "1476483ad",
            "instruction": "mov rcx, rdi"
          },
          {
            "addr": "1476483b0",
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
            "addr": "1476483b6",
            "instruction": "cmp [rbp+6A0h+var_160], 1",
            "label": "loc_1476483B6"
          },
          {
            "addr": "1476483bd",
            "instruction": "jnz short loc_1476483C7",
            "refs": [
              {
                "addr": "0x1476483c7",
                "name": "loc_1476483C7"
              }
            ]
          },
          {
            "addr": "1476483bf",
            "instruction": "mov rcx, r15"
          },
          {
            "addr": "1476483c2",
            "instruction": "call sub_140923AA0",
            "refs": [
              {
                "addr": "0x140923aa0",
                "name": "sub_140923AA0"
              }
            ]
          },
          {
            "addr": "1476483c7",
            "instruction": "mov rcx, rbx",
            "label": "loc_1476483C7"
          },
          {
            "addr": "1476483ca",
            "instruction": "call sub_141360D00",
            "refs": [
              {
                "addr": "0x141360d00",
                "name": "sub_141360D00"
              }
            ]
          },
          {
            "addr": "1476483cf",
            "instruction": "mov rsi, qword ptr [rbp+6A0h+var_370+8]"
          },
          {
            "addr": "1476483d6",
            "instruction": "test rsi, rsi"
          },
          {
            "addr": "1476483d9",
            "instruction": "jz short loc_147648406",
            "refs": [
              {
                "addr": "0x147648406",
                "name": "loc_147648406"
              }
            ]
          },
          {
            "addr": "1476483db",
            "instruction": "lock dec dword ptr [rsi+8]"
          },
          {
            "addr": "1476483df",
            "instruction": "jnz short loc_147648406",
            "refs": [
              {
                "addr": "0x147648406",
                "name": "loc_147648406"
              }
            ]
          },
          {
            "addr": "1476483e1",
            "instruction": "mov rax, [rsi]"
          },
          {
            "addr": "1476483e4",
            "instruction": "mov rax, [rax]"
          },
          {
            "addr": "1476483e7",
            "instruction": "mov rcx, rsi"
          },
          {
            "addr": "1476483ea",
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
            "addr": "1476483f0",
            "instruction": "lock dec dword ptr [rsi+0Ch]"
          },
          {
            "addr": "1476483f4",
            "instruction": "jnz short loc_147648406",
            "refs": [
              {
                "addr": "0x147648406",
                "name": "loc_147648406"
              }
            ]
          },
          {
            "addr": "1476483f6",
            "instruction": "mov rax, [rsi]"
          },
          {
            "addr": "1476483f9",
            "instruction": "mov rax, [rax+8]"
          },
          {
            "addr": "1476483fd",
            "instruction": "mov rcx, rsi"
          },
          {
            "addr": "147648400",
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
            "addr": "147648406",
            "instruction": "mov rsi, qword ptr [rbp+6A0h+var_80+8]",
            "label": "loc_147648406"
          },
          {
            "addr": "14764840d",
            "instruction": "test rsi, rsi"
          },
          {
            "addr": "147648410",
            "instruction": "jz short loc_14764843D",
            "refs": [
              {
                "addr": "0x14764843d",
                "name": "loc_14764843D"
              }
            ]
          },
          {
            "addr": "147648412",
            "instruction": "lock dec dword ptr [rsi+8]"
          },
          {
            "addr": "147648416",
            "instruction": "jnz short loc_14764843D",
            "refs": [
              {
                "addr": "0x14764843d",
                "name": "loc_14764843D"
              }
            ]
          },
          {
            "addr": "147648418",
            "instruction": "mov rax, [rsi]"
          },
          {
            "addr": "14764841b",
            "instruction": "mov rax, [rax]"
          },
          {
            "addr": "14764841e",
            "instruction": "mov rcx, rsi"
          },
          {
            "addr": "147648421",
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
            "addr": "147648427",
            "instruction": "lock dec dword ptr [rsi+0Ch]"
          },
          {
            "addr": "14764842b",
            "instruction": "jnz short loc_14764843D",
            "refs": [
              {
                "addr": "0x14764843d",
                "name": "loc_14764843D"
              }
            ]
          },
          {
            "addr": "14764842d",
            "instruction": "mov rax, [rsi]"
          },
          {
            "addr": "147648430",
            "instruction": "mov rax, [rax+8]"
          }
        ],
        "stack_frame": [
          {
            "name": "var_778",
            "offset": "0xf0",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_710",
            "offset": "0x158",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_700",
            "offset": "0x168",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_6F8",
            "offset": "0x170",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_640",
            "offset": "0x228",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_630",
            "offset": "0x238",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_4B0",
            "offset": "0x3b8",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_430",
            "offset": "0x438",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "Src",
            "offset": "0x440",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_420",
            "offset": "0x448",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_370",
            "offset": "0x4f8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_360",
            "offset": "0x508",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_1E0",
            "offset": "0x688",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_160",
            "offset": "0x708",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_158",
            "offset": "0x710",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_150",
            "offset": "0x718",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_118",
            "offset": "0x750",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_110",
            "offset": "0x758",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_108",
            "offset": "0x760",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_100",
            "offset": "0x768",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_F8",
            "offset": "0x770",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_E8",
            "offset": "0x780",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_E0",
            "offset": "0x788",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_D8",
            "offset": "0x790",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_D0",
            "offset": "0x798",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_C8",
            "offset": "0x7a0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_C0",
            "offset": "0x7a8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_B8",
            "offset": "0x7b0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_B0",
            "offset": "0x7b8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_A0",
            "offset": "0x7c8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_98",
            "offset": "0x7d0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_90",
            "offset": "0x7d8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_80",
            "offset": "0x7e8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_68",
            "offset": "0x800",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_60",
            "offset": "0x808",
            "size": "0x8",
            "type": "void *"
          },
          {
            "name": "var_58",
            "offset": "0x810",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_50",
            "offset": "0x818",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "__saved_registers",
            "offset": "0x868",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "__return_address",
            "offset": "0x870",
            "size": "0x8",
            "type": "_UNKNOWN *"
          },
          {
            "name": "arg_8",
            "offset": "0x880",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "arg_20",
            "offset": "0x898",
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
            "type": "const void *"
          },
          {
            "name": "arg2",
            "type": "__int64"
          },
          {
            "name": "arg3",
            "type": "__int64"
          },
          {
            "name": "arg4",
            "type": "__int64"
          }
        ]
      },
      "instruction_count": 250,
      "total_instructions": null,
      "cursor": {
        "next": 250
      }
    },
    {
      "addr": "0x147647FB0",
      "asm": {
        "name": "sub_147647FB0",
        "start_ea": "0x147647fb0",
        "segment": ".text",
        "lines": [
          {
            "addr": "147648434",
            "instruction": "mov rcx, rsi"
          },
          {
            "addr": "147648437",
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
            "addr": "14764843d",
            "instruction": "mov rax, [rbp+6A0h+var_68]",
            "label": "loc_14764843D"
          },
          {
            "addr": "147648444",
            "instruction": "mov rsi, [rax+8]"
          },
          {
            "addr": "147648448",
            "instruction": "test rsi, rsi"
          },
          {
            "addr": "14764844b",
            "instruction": "jz short loc_147648478",
            "refs": [
              {
                "addr": "0x147648478",
                "name": "loc_147648478"
              }
            ]
          },
          {
            "addr": "14764844d",
            "instruction": "lock dec dword ptr [rsi+8]"
          },
          {
            "addr": "147648451",
            "instruction": "jnz short loc_147648478",
            "refs": [
              {
                "addr": "0x147648478",
                "name": "loc_147648478"
              }
            ]
          },
          {
            "addr": "147648453",
            "instruction": "mov rax, [rsi]"
          },
          {
            "addr": "147648456",
            "instruction": "mov rax, [rax]"
          },
          {
            "addr": "147648459",
            "instruction": "mov rcx, rsi"
          },
          {
            "addr": "14764845c",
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
            "addr": "147648462",
            "instruction": "lock dec dword ptr [rsi+0Ch]"
          },
          {
            "addr": "147648466",
            "instruction": "jnz short loc_147648478",
            "refs": [
              {
                "addr": "0x147648478",
                "name": "loc_147648478"
              }
            ]
          },
          {
            "addr": "147648468",
            "instruction": "mov rax, [rsi]"
          },
          {
            "addr": "14764846b",
            "instruction": "mov rax, [rax+8]"
          },
          {
            "addr": "14764846f",
            "instruction": "mov rcx, rsi"
          },
          {
            "addr": "147648472",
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
            "addr": "147648478",
            "instruction": "movaps xmm6, [rbp+6A0h+var_50]",
            "label": "loc_147648478"
          },
          {
            "addr": "14764847f",
            "instruction": "add rsp, 6E8h"
          },
          {
            "addr": "147648486",
            "instruction": "pop rbx"
          },
          {
            "addr": "147648487",
            "instruction": "pop rdi"
          },
          {
            "addr": "147648488",
            "instruction": "pop rsi"
          },
          {
            "addr": "147648489",
            "instruction": "pop r12"
          },
          {
            "addr": "14764848b",
            "instruction": "pop r13"
          },
          {
            "addr": "14764848d",
            "instruction": "pop r14"
          },
          {
            "addr": "14764848f",
            "instruction": "pop r15"
          },
          {
            "addr": "147648491",
            "instruction": "pop rbp"
          },
          {
            "addr": "147648492",
            "instruction": "retn"
          },
          {
            "addr": "147648493",
            "instruction": "mov ecx, 2D0h",
            "label": "loc_147648493"
          },
          {
            "addr": "147648498",
            "instruction": "call sub_141320A60",
            "refs": [
              {
                "addr": "0x141320a60",
                "name": "sub_141320A60"
              }
            ]
          },
          {
            "addr": "14764849d",
            "instruction": "nop"
          },
          {
            "addr": "14764849e",
            "instruction": "jmp loc_1476481CE",
            "label": "loc_14764849E",
            "refs": [
              {
                "addr": "0x1476481ce",
                "name": "loc_1476481CE"
              }
            ]
          },
          {
            "addr": "1476484b0",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_1476484B0"
          },
          {
            "addr": "1476484b5",
            "instruction": "push rbp"
          },
          {
            "addr": "1476484b6",
            "instruction": "push r15"
          },
          {
            "addr": "1476484b8",
            "instruction": "push r14"
          },
          {
            "addr": "1476484ba",
            "instruction": "push r13"
          },
          {
            "addr": "1476484bc",
            "instruction": "push r12"
          },
          {
            "addr": "1476484be",
            "instruction": "push rsi"
          },
          {
            "addr": "1476484bf",
            "instruction": "push rdi"
          },
          {
            "addr": "1476484c0",
            "instruction": "push rbx"
          },
          {
            "addr": "1476484c1",
            "instruction": "sub rsp, 38h"
          },
          {
            "addr": "1476484c5",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "1476484cc",
            "instruction": "movaps [rsp+70h+var_50], xmm6"
          },
          {
            "addr": "1476484d1",
            "instruction": "cmp [rbp+6A0h+var_160], 1"
          },
          {
            "addr": "1476484d8",
            "instruction": "jnz short loc_1476484E6",
            "refs": [
              {
                "addr": "0x1476484e6",
                "name": "loc_1476484E6"
              }
            ]
          },
          {
            "addr": "1476484da",
            "instruction": "lea rcx, [rbp+6A0h+var_1E0]"
          },
          {
            "addr": "1476484e1",
            "instruction": "call sub_140923AA0",
            "refs": [
              {
                "addr": "0x140923aa0",
                "name": "sub_140923AA0"
              }
            ]
          },
          {
            "addr": "1476484e6",
            "instruction": "lea rcx, [rbp+6A0h+var_360]",
            "label": "loc_1476484E6"
          },
          {
            "addr": "1476484ed",
            "instruction": "call sub_141360D00",
            "refs": [
              {
                "addr": "0x141360d00",
                "name": "sub_141360D00"
              }
            ]
          },
          {
            "addr": "1476484f2",
            "instruction": "movaps xmm6, [rsp+70h+var_50]"
          },
          {
            "addr": "1476484f7",
            "instruction": "add rsp, 38h"
          },
          {
            "addr": "1476484fb",
            "instruction": "pop rbx"
          },
          {
            "addr": "1476484fc",
            "instruction": "pop rdi"
          },
          {
            "addr": "1476484fd",
            "instruction": "pop rsi"
          },
          {
            "addr": "1476484fe",
            "instruction": "pop r12"
          },
          {
            "addr": "147648500",
            "instruction": "pop r13"
          },
          {
            "addr": "147648502",
            "instruction": "pop r14"
          },
          {
            "addr": "147648504",
            "instruction": "pop r15"
          },
          {
            "addr": "147648506",
            "instruction": "pop rbp"
          },
          {
            "addr": "147648507",
            "instruction": "retn"
          },
          {
            "addr": "147648510",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_147648510"
          },
          {
            "addr": "147648515",
            "instruction": "push rbp"
          },
          {
            "addr": "147648516",
            "instruction": "push r15"
          },
          {
            "addr": "147648518",
            "instruction": "push r14"
          },
          {
            "addr": "14764851a",
            "instruction": "push r13"
          },
          {
            "addr": "14764851c",
            "instruction": "push r12"
          },
          {
            "addr": "14764851e",
            "instruction": "push rsi"
          },
          {
            "addr": "14764851f",
            "instruction": "push rdi"
          },
          {
            "addr": "147648520",
            "instruction": "push rbx"
          },
          {
            "addr": "147648521",
            "instruction": "sub rsp, 38h"
          },
          {
            "addr": "147648525",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "14764852c",
            "instruction": "movaps [rsp+70h+var_50], xmm6"
          },
          {
            "addr": "147648531",
            "instruction": "cmp [rbp+6A0h+var_430], 1"
          },
          {
            "addr": "147648538",
            "instruction": "jnz short loc_147648546",
            "refs": [
              {
                "addr": "0x147648546",
                "name": "loc_147648546"
              }
            ]
          },
          {
            "addr": "14764853a",
            "instruction": "lea rcx, [rbp+6A0h+var_4B0]"
          },
          {
            "addr": "147648541",
            "instruction": "call sub_140923AA0",
            "refs": [
              {
                "addr": "0x140923aa0",
                "name": "sub_140923AA0"
              }
            ]
          },
          {
            "addr": "147648546",
            "instruction": "lea rcx, [rbp+6A0h+var_630]",
            "label": "loc_147648546"
          },
          {
            "addr": "14764854a",
            "instruction": "call sub_141360D00",
            "refs": [
              {
                "addr": "0x141360d00",
                "name": "sub_141360D00"
              }
            ]
          },
          {
            "addr": "14764854f",
            "instruction": "movaps xmm6, [rsp+70h+var_50]"
          },
          {
            "addr": "147648554",
            "instruction": "add rsp, 38h"
          },
          {
            "addr": "147648558",
            "instruction": "pop rbx"
          },
          {
            "addr": "147648559",
            "instruction": "pop rdi"
          },
          {
            "addr": "14764855a",
            "instruction": "pop rsi"
          },
          {
            "addr": "14764855b",
            "instruction": "pop r12"
          },
          {
            "addr": "14764855d",
            "instruction": "pop r13"
          },
          {
            "addr": "14764855f",
            "instruction": "pop r14"
          },
          {
            "addr": "147648561",
            "instruction": "pop r15"
          },
          {
            "addr": "147648563",
            "instruction": "pop rbp"
          },
          {
            "addr": "147648564",
            "instruction": "retn"
          },
          {
            "addr": "147648570",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_147648570"
          },
          {
            "addr": "147648575",
            "instruction": "push rbp"
          },
          {
            "addr": "147648576",
            "instruction": "push r15"
          },
          {
            "addr": "147648578",
            "instruction": "push r14"
          },
          {
            "addr": "14764857a",
            "instruction": "push r13"
          },
          {
            "addr": "14764857c",
            "instruction": "push r12"
          },
          {
            "addr": "14764857e",
            "instruction": "push rsi"
          },
          {
            "addr": "14764857f",
            "instruction": "push rdi"
          },
          {
            "addr": "147648580",
            "instruction": "push rbx"
          },
          {
            "addr": "147648581",
            "instruction": "sub rsp, 38h"
          },
          {
            "addr": "147648585",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "14764858c",
            "instruction": "movaps [rsp+70h+var_50], xmm6"
          },
          {
            "addr": "147648591",
            "instruction": "lea rcx, [rbp+6A0h+var_640]"
          },
          {
            "addr": "147648595",
            "instruction": "call sub_1408AF1B0",
            "refs": [
              {
                "addr": "0x1408af1b0",
                "name": "sub_1408AF1B0"
              }
            ]
          },
          {
            "addr": "14764859a",
            "instruction": "movaps xmm6, [rsp+70h+var_50]"
          },
          {
            "addr": "14764859f",
            "instruction": "add rsp, 38h"
          },
          {
            "addr": "1476485a3",
            "instruction": "pop rbx"
          },
          {
            "addr": "1476485a4",
            "instruction": "pop rdi"
          },
          {
            "addr": "1476485a5",
            "instruction": "pop rsi"
          },
          {
            "addr": "1476485a6",
            "instruction": "pop r12"
          },
          {
            "addr": "1476485a8",
            "instruction": "pop r13"
          },
          {
            "addr": "1476485aa",
            "instruction": "pop r14"
          },
          {
            "addr": "1476485ac",
            "instruction": "pop r15"
          },
          {
            "addr": "1476485ae",
            "instruction": "pop rbp"
          },
          {
            "addr": "1476485af",
            "instruction": "retn"
          },
          {
            "addr": "1476485b0",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_1476485B0"
          },
          {
            "addr": "1476485b5",
            "instruction": "push rbp"
          },
          {
            "addr": "1476485b6",
            "instruction": "push r15"
          },
          {
            "addr": "1476485b8",
            "instruction": "push r14"
          },
          {
            "addr": "1476485ba",
            "instruction": "push r13"
          },
          {
            "addr": "1476485bc",
            "instruction": "push r12"
          },
          {
            "addr": "1476485be",
            "instruction": "push rsi"
          },
          {
            "addr": "1476485bf",
            "instruction": "push rdi"
          },
          {
            "addr": "1476485c0",
            "instruction": "push rbx"
          },
          {
            "addr": "1476485c1",
            "instruction": "sub rsp, 38h"
          },
          {
            "addr": "1476485c5",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "1476485cc",
            "instruction": "movaps [rsp+70h+var_50], xmm6"
          },
          {
            "addr": "1476485d1",
            "instruction": "mov rcx, [rbp+6A0h+var_B8]"
          },
          {
            "addr": "1476485d8",
            "instruction": "mov rax, [rbp+6A0h+var_60]"
          },
          {
            "addr": "1476485df",
            "instruction": "cmp byte ptr [rax+2C8h], 1"
          },
          {
            "addr": "1476485e6",
            "instruction": "jnz short loc_1476485ED",
            "refs": [
              {
                "addr": "0x1476485ed",
                "name": "loc_1476485ED"
              }
            ]
          },
          {
            "addr": "1476485e8",
            "instruction": "call sub_140923AA0",
            "refs": [
              {
                "addr": "0x140923aa0",
                "name": "sub_140923AA0"
              }
            ]
          },
          {
            "addr": "1476485ed",
            "instruction": "mov rcx, [rbp+6A0h+var_C0]",
            "label": "loc_1476485ED"
          },
          {
            "addr": "1476485f4",
            "instruction": "call sub_141360D00",
            "refs": [
              {
                "addr": "0x141360d00",
                "name": "sub_141360D00"
              }
            ]
          },
          {
            "addr": "1476485f9",
            "instruction": "movaps xmm6, [rsp+70h+var_50]"
          },
          {
            "addr": "1476485fe",
            "instruction": "add rsp, 38h"
          },
          {
            "addr": "147648602",
            "instruction": "pop rbx"
          },
          {
            "addr": "147648603",
            "instruction": "pop rdi"
          },
          {
            "addr": "147648604",
            "instruction": "pop rsi"
          },
          {
            "addr": "147648605",
            "instruction": "pop r12"
          },
          {
            "addr": "147648607",
            "instruction": "pop r13"
          },
          {
            "addr": "147648609",
            "instruction": "pop r14"
          },
          {
            "addr": "14764860b",
            "instruction": "pop r15"
          },
          {
            "addr": "14764860d",
            "instruction": "pop rbp"
          },
          {
            "addr": "14764860e",
            "instruction": "retn"
          },
          {
            "addr": "147648610",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_147648610"
          },
          {
            "addr": "147648615",
            "instruction": "push rbp"
          },
          {
            "addr": "147648616",
            "instruction": "push r15"
          },
          {
            "addr": "147648618",
            "instruction": "push r14"
          },
          {
            "addr": "14764861a",
            "instruction": "push r13"
          },
          {
            "addr": "14764861c",
            "instruction": "push r12"
          },
          {
            "addr": "14764861e",
            "instruction": "push rsi"
          },
          {
            "addr": "14764861f",
            "instruction": "push rdi"
          },
          {
            "addr": "147648620",
            "instruction": "push rbx"
          },
          {
            "addr": "147648621",
            "instruction": "sub rsp, 38h"
          },
          {
            "addr": "147648625",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "14764862c",
            "instruction": "movaps [rsp+70h+var_50], xmm6"
          },
          {
            "addr": "147648631",
            "instruction": "mov rcx, [rbp+6A0h+var_C8]"
          },
          {
            "addr": "147648638",
            "instruction": "call sub_1408AF1B0",
            "refs": [
              {
                "addr": "0x1408af1b0",
                "name": "sub_1408AF1B0"
              }
            ]
          },
          {
            "addr": "14764863d",
            "instruction": "movaps xmm6, [rsp+70h+var_50]"
          },
          {
            "addr": "147648642",
            "instruction": "add rsp, 38h"
          },
          {
            "addr": "147648646",
            "instruction": "pop rbx"
          },
          {
            "addr": "147648647",
            "instruction": "pop rdi"
          },
          {
            "addr": "147648648",
            "instruction": "pop rsi"
          },
          {
            "addr": "147648649",
            "instruction": "pop r12"
          },
          {
            "addr": "14764864b",
            "instruction": "pop r13"
          },
          {
            "addr": "14764864d",
            "instruction": "pop r14"
          },
          {
            "addr": "14764864f",
            "instruction": "pop r15"
          },
          {
            "addr": "147648651",
            "instruction": "pop rbp"
          },
          {
            "addr": "147648652",
            "instruction": "retn"
          },
          {
            "addr": "147648660",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_147648660"
          },
          {
            "addr": "147648665",
            "instruction": "push rbp"
          },
          {
            "addr": "147648666",
            "instruction": "push r15"
          },
          {
            "addr": "147648668",
            "instruction": "push r14"
          },
          {
            "addr": "14764866a",
            "instruction": "push r13"
          },
          {
            "addr": "14764866c",
            "instruction": "push r12"
          },
          {
            "addr": "14764866e",
            "instruction": "push rsi"
          },
          {
            "addr": "14764866f",
            "instruction": "push rdi"
          },
          {
            "addr": "147648670",
            "instruction": "push rbx"
          },
          {
            "addr": "147648671",
            "instruction": "sub rsp, 38h"
          },
          {
            "addr": "147648675",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "14764867c",
            "instruction": "movaps [rsp+70h+var_50], xmm6"
          },
          {
            "addr": "147648681",
            "instruction": "call __std_terminate",
            "refs": [
              {
                "addr": "0x1500cbed0",
                "name": "__std_terminate"
              }
            ]
          },
          {
            "addr": "147648686",
            "instruction": "int 3; Trap to Debugger",
            "comments": [
              "Trap to Debugger"
            ]
          },
          {
            "addr": "147648690",
            "instruction": "mov [rsp+720h+var_710], rdx",
            "label": "loc_147648690"
          },
          {
            "addr": "147648695",
            "instruction": "push rbp"
          },
          {
            "addr": "147648696",
            "instruction": "push r15"
          },
          {
            "addr": "147648698",
            "instruction": "push r14"
          },
          {
            "addr": "14764869a",
            "instruction": "push r13"
          },
          {
            "addr": "14764869c",
            "instruction": "push r12"
          },
          {
            "addr": "14764869e",
            "instruction": "push rsi"
          },
          {
            "addr": "14764869f",
            "instruction": "push rdi"
          },
          {
            "addr": "1476486a0",
            "instruction": "push rbx"
          },
          {
            "addr": "1476486a1",
            "instruction": "sub rsp, 38h"
          },
          {
            "addr": "1476486a5",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "1476486ac",
            "instruction": "movaps [rsp+798h+var_778], xmm6"
          },
          {
            "addr": "1476486b1",
            "instruction": "mov rcx, cs:off_1538E3BF8",
            "refs": [
              {
                "addr": "0x1538e3bf8",
                "name": "off_1538E3BF8"
              }
            ]
          },
          {
            "addr": "1476486b8",
            "instruction": "mov rax, [rcx]"
          },
          {
            "addr": "1476486bb",
            "instruction": "mov rax, [rax+10h]"
          },
          {
            "addr": "1476486bf",
            "instruction": "mov rdx, [rbp+6A0h+var_60]",
            "label": "loc_1476486BF"
          },
          {
            "addr": "1476486c6",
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
            "addr": "1476486cc",
            "instruction": "nop"
          },
          {
            "addr": "1476486cd",
            "instruction": "xor ecx, ecx; pExceptionObject",
            "label": "loc_1476486CD",
            "comments": [
              "pExceptionObject"
            ]
          },
          {
            "addr": "1476486cf",
            "instruction": "xor edx, edx; pThrowInfo",
            "comments": [
              "pThrowInfo"
            ]
          },
          {
            "addr": "1476486d1",
            "instruction": "call _CxxThrowException",
            "refs": [
              {
                "addr": "0x1500cbe10",
                "name": "_CxxThrowException"
              }
            ]
          },
          {
            "addr": "1476486e0",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_1476486E0"
          },
          {
            "addr": "1476486e5",
            "instruction": "push rbp"
          },
          {
            "addr": "1476486e6",
            "instruction": "push r15"
          },
          {
            "addr": "1476486e8",
            "instruction": "push r14"
          },
          {
            "addr": "1476486ea",
            "instruction": "push r13"
          },
          {
            "addr": "1476486ec",
            "instruction": "push r12"
          },
          {
            "addr": "1476486ee",
            "instruction": "push rsi"
          },
          {
            "addr": "1476486ef",
            "instruction": "push rdi"
          },
          {
            "addr": "1476486f0",
            "instruction": "push rbx"
          },
          {
            "addr": "1476486f1",
            "instruction": "sub rsp, 38h"
          },
          {
            "addr": "1476486f5",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "1476486fc",
            "instruction": "movaps [rsp+70h+var_50], xmm6"
          },
          {
            "addr": "147648701",
            "instruction": "mov rax, [rbp+6A0h+var_158]"
          },
          {
            "addr": "147648708",
            "instruction": "test rax, rax"
          },
          {
            "addr": "14764870b",
            "instruction": "jz short loc_14764871E",
            "refs": [
              {
                "addr": "0x14764871e",
                "name": "loc_14764871E"
              }
            ]
          },
          {
            "addr": "14764870d",
            "instruction": "mov rax, [rax+8]"
          },
          {
            "addr": "147648711",
            "instruction": "lea rcx, [rbp+6A0h+var_158]"
          },
          {
            "addr": "147648718",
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
            "addr": "14764871e",
            "instruction": "movaps xmm6, [rsp+70h+var_50]",
            "label": "loc_14764871E"
          },
          {
            "addr": "147648723",
            "instruction": "add rsp, 38h"
          },
          {
            "addr": "147648727",
            "instruction": "pop rbx"
          },
          {
            "addr": "147648728",
            "instruction": "pop rdi"
          },
          {
            "addr": "147648729",
            "instruction": "pop rsi"
          },
          {
            "addr": "14764872a",
            "instruction": "pop r12"
          },
          {
            "addr": "14764872c",
            "instruction": "pop r13"
          },
          {
            "addr": "14764872e",
            "instruction": "pop r14"
          },
          {
            "addr": "147648730",
            "instruction": "pop r15"
          },
          {
            "addr": "147648732",
            "instruction": "pop rbp"
          },
          {
            "addr": "147648733",
            "instruction": "retn"
          },
          {
            "addr": "147648740",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_147648740"
          },
          {
            "addr": "147648745",
            "instruction": "push rbp"
          },
          {
            "addr": "147648746",
            "instruction": "push r15"
          },
          {
            "addr": "147648748",
            "instruction": "push r14"
          },
          {
            "addr": "14764874a",
            "instruction": "push r13"
          },
          {
            "addr": "14764874c",
            "instruction": "push r12"
          },
          {
            "addr": "14764874e",
            "instruction": "push rsi"
          },
          {
            "addr": "14764874f",
            "instruction": "push rdi"
          },
          {
            "addr": "147648750",
            "instruction": "push rbx"
          },
          {
            "addr": "147648751",
            "instruction": "sub rsp, 38h"
          },
          {
            "addr": "147648755",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "14764875c",
            "instruction": "movaps [rsp+70h+var_50], xmm6"
          },
          {
            "addr": "147648761",
            "instruction": "lea rcx, [rbp+6A0h+var_A0]"
          },
          {
            "addr": "147648768",
            "instruction": "call sub_1408AF1B0",
            "refs": [
              {
                "addr": "0x1408af1b0",
                "name": "sub_1408AF1B0"
              }
            ]
          },
          {
            "addr": "14764876d",
            "instruction": "movaps xmm6, [rsp+70h+var_50]"
          }
        ],
        "stack_frame": [
          {
            "name": "var_778",
            "offset": "0xf0",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_710",
            "offset": "0x158",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_700",
            "offset": "0x168",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_6F8",
            "offset": "0x170",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_640",
            "offset": "0x228",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_630",
            "offset": "0x238",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_4B0",
            "offset": "0x3b8",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_430",
            "offset": "0x438",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "Src",
            "offset": "0x440",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_420",
            "offset": "0x448",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_370",
            "offset": "0x4f8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_360",
            "offset": "0x508",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_1E0",
            "offset": "0x688",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_160",
            "offset": "0x708",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_158",
            "offset": "0x710",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_150",
            "offset": "0x718",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_118",
            "offset": "0x750",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_110",
            "offset": "0x758",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_108",
            "offset": "0x760",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_100",
            "offset": "0x768",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_F8",
            "offset": "0x770",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_E8",
            "offset": "0x780",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_E0",
            "offset": "0x788",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_D8",
            "offset": "0x790",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_D0",
            "offset": "0x798",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_C8",
            "offset": "0x7a0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_C0",
            "offset": "0x7a8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_B8",
            "offset": "0x7b0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_B0",
            "offset": "0x7b8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_A0",
            "offset": "0x7c8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_98",
            "offset": "0x7d0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_90",
            "offset": "0x7d8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_80",
            "offset": "0x7e8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_68",
            "offset": "0x800",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_60",
            "offset": "0x808",
            "size": "0x8",
            "type": "void *"
          },
          {
            "name": "var_58",
            "offset": "0x810",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_50",
            "offset": "0x818",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "__saved_registers",
            "offset": "0x868",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "__return_address",
            "offset": "0x870",
            "size": "0x8",
            "type": "_UNKNOWN *"
          },
          {
            "name": "arg_8",
            "offset": "0x880",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "arg_20",
            "offset": "0x898",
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
            "type": "const void *"
          },
          {
            "name": "arg2",
            "type": "__int64"
          },
          {
            "name": "arg3",
            "type": "__int64"
          },
          {
            "name": "arg4",
            "type": "__int64"
          }
        ]
      },
      "instruction_count": 250,
      "total_instructions": null,
      "cursor": {
        "next": 500
      }
    },
    {
      "addr": "0x147647FB0",
      "asm": {
        "name": "sub_147647FB0",
        "start_ea": "0x147647fb0",
        "segment": ".text",
        "lines": [
          {
            "addr": "147648772",
            "instruction": "add rsp, 38h"
          },
          {
            "addr": "147648776",
            "instruction": "pop rbx"
          },
          {
            "addr": "147648777",
            "instruction": "pop rdi"
          },
          {
            "addr": "147648778",
            "instruction": "pop rsi"
          },
          {
            "addr": "147648779",
            "instruction": "pop r12"
          },
          {
            "addr": "14764877b",
            "instruction": "pop r13"
          },
          {
            "addr": "14764877d",
            "instruction": "pop r14"
          },
          {
            "addr": "14764877f",
            "instruction": "pop r15"
          },
          {
            "addr": "147648781",
            "instruction": "pop rbp"
          },
          {
            "addr": "147648782",
            "instruction": "retn"
          },
          {
            "addr": "147648790",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_147648790"
          },
          {
            "addr": "147648795",
            "instruction": "push rbp"
          },
          {
            "addr": "147648796",
            "instruction": "push r15"
          },
          {
            "addr": "147648798",
            "instruction": "push r14"
          },
          {
            "addr": "14764879a",
            "instruction": "push r13"
          },
          {
            "addr": "14764879c",
            "instruction": "push r12"
          },
          {
            "addr": "14764879e",
            "instruction": "push rsi"
          },
          {
            "addr": "14764879f",
            "instruction": "push rdi"
          },
          {
            "addr": "1476487a0",
            "instruction": "push rbx"
          },
          {
            "addr": "1476487a1",
            "instruction": "sub rsp, 38h"
          },
          {
            "addr": "1476487a5",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "1476487ac",
            "instruction": "movaps [rsp+70h+var_50], xmm6"
          },
          {
            "addr": "1476487b1",
            "instruction": "lea rcx, [rbp+6A0h+var_6F8]"
          },
          {
            "addr": "1476487b5",
            "instruction": "call sub_147647F40",
            "refs": [
              {
                "addr": "0x147647f40",
                "name": "sub_147647F40"
              }
            ]
          },
          {
            "addr": "1476487ba",
            "instruction": "movaps xmm6, [rsp+70h+var_50]"
          },
          {
            "addr": "1476487bf",
            "instruction": "add rsp, 38h"
          },
          {
            "addr": "1476487c3",
            "instruction": "pop rbx"
          },
          {
            "addr": "1476487c4",
            "instruction": "pop rdi"
          },
          {
            "addr": "1476487c5",
            "instruction": "pop rsi"
          },
          {
            "addr": "1476487c6",
            "instruction": "pop r12"
          },
          {
            "addr": "1476487c8",
            "instruction": "pop r13"
          },
          {
            "addr": "1476487ca",
            "instruction": "pop r14"
          },
          {
            "addr": "1476487cc",
            "instruction": "pop r15"
          },
          {
            "addr": "1476487ce",
            "instruction": "pop rbp"
          },
          {
            "addr": "1476487cf",
            "instruction": "retn"
          },
          {
            "addr": "1476487d0",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_1476487D0"
          },
          {
            "addr": "1476487d5",
            "instruction": "push rbp"
          },
          {
            "addr": "1476487d6",
            "instruction": "push r15"
          },
          {
            "addr": "1476487d8",
            "instruction": "push r14"
          },
          {
            "addr": "1476487da",
            "instruction": "push r13"
          },
          {
            "addr": "1476487dc",
            "instruction": "push r12"
          },
          {
            "addr": "1476487de",
            "instruction": "push rsi"
          },
          {
            "addr": "1476487df",
            "instruction": "push rdi"
          },
          {
            "addr": "1476487e0",
            "instruction": "push rbx"
          },
          {
            "addr": "1476487e1",
            "instruction": "sub rsp, 38h"
          },
          {
            "addr": "1476487e5",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "1476487ec",
            "instruction": "movaps [rsp+70h+var_50], xmm6"
          },
          {
            "addr": "1476487f1",
            "instruction": "lea rcx, [rbp+6A0h+var_90]"
          },
          {
            "addr": "1476487f8",
            "instruction": "call sub_1408AF1B0",
            "refs": [
              {
                "addr": "0x1408af1b0",
                "name": "sub_1408AF1B0"
              }
            ]
          },
          {
            "addr": "1476487fd",
            "instruction": "lea rcx, [rbp+6A0h+Src]"
          },
          {
            "addr": "147648804",
            "instruction": "call sub_147647F40",
            "refs": [
              {
                "addr": "0x147647f40",
                "name": "sub_147647F40"
              }
            ]
          },
          {
            "addr": "147648809",
            "instruction": "movaps xmm6, [rsp+70h+var_50]"
          },
          {
            "addr": "14764880e",
            "instruction": "add rsp, 38h"
          },
          {
            "addr": "147648812",
            "instruction": "pop rbx"
          },
          {
            "addr": "147648813",
            "instruction": "pop rdi"
          },
          {
            "addr": "147648814",
            "instruction": "pop rsi"
          },
          {
            "addr": "147648815",
            "instruction": "pop r12"
          },
          {
            "addr": "147648817",
            "instruction": "pop r13"
          },
          {
            "addr": "147648819",
            "instruction": "pop r14"
          },
          {
            "addr": "14764881b",
            "instruction": "pop r15"
          },
          {
            "addr": "14764881d",
            "instruction": "pop rbp"
          },
          {
            "addr": "14764881e",
            "instruction": "retn"
          },
          {
            "addr": "147648820",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_147648820"
          },
          {
            "addr": "147648825",
            "instruction": "push rbp"
          },
          {
            "addr": "147648826",
            "instruction": "push r15"
          },
          {
            "addr": "147648828",
            "instruction": "push r14"
          },
          {
            "addr": "14764882a",
            "instruction": "push r13"
          },
          {
            "addr": "14764882c",
            "instruction": "push r12"
          },
          {
            "addr": "14764882e",
            "instruction": "push rsi"
          },
          {
            "addr": "14764882f",
            "instruction": "push rdi"
          },
          {
            "addr": "147648830",
            "instruction": "push rbx"
          },
          {
            "addr": "147648831",
            "instruction": "sub rsp, 38h"
          },
          {
            "addr": "147648835",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "14764883c",
            "instruction": "movaps [rsp+70h+var_50], xmm6"
          },
          {
            "addr": "147648841",
            "instruction": "lea rcx, [rbp+6A0h+var_370]"
          },
          {
            "addr": "147648848",
            "instruction": "call sub_1408AF1B0",
            "refs": [
              {
                "addr": "0x1408af1b0",
                "name": "sub_1408AF1B0"
              }
            ]
          },
          {
            "addr": "14764884d",
            "instruction": "movaps xmm6, [rsp+70h+var_50]"
          },
          {
            "addr": "147648852",
            "instruction": "add rsp, 38h"
          },
          {
            "addr": "147648856",
            "instruction": "pop rbx"
          },
          {
            "addr": "147648857",
            "instruction": "pop rdi"
          },
          {
            "addr": "147648858",
            "instruction": "pop rsi"
          },
          {
            "addr": "147648859",
            "instruction": "pop r12"
          },
          {
            "addr": "14764885b",
            "instruction": "pop r13"
          },
          {
            "addr": "14764885d",
            "instruction": "pop r14"
          },
          {
            "addr": "14764885f",
            "instruction": "pop r15"
          },
          {
            "addr": "147648861",
            "instruction": "pop rbp"
          },
          {
            "addr": "147648862",
            "instruction": "retn"
          },
          {
            "addr": "147648870",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_147648870"
          },
          {
            "addr": "147648875",
            "instruction": "push rbp"
          },
          {
            "addr": "147648876",
            "instruction": "push r15"
          },
          {
            "addr": "147648878",
            "instruction": "push r14"
          },
          {
            "addr": "14764887a",
            "instruction": "push r13"
          },
          {
            "addr": "14764887c",
            "instruction": "push r12"
          },
          {
            "addr": "14764887e",
            "instruction": "push rsi"
          },
          {
            "addr": "14764887f",
            "instruction": "push rdi"
          },
          {
            "addr": "147648880",
            "instruction": "push rbx"
          },
          {
            "addr": "147648881",
            "instruction": "sub rsp, 38h"
          },
          {
            "addr": "147648885",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "14764888c",
            "instruction": "movaps [rsp+70h+var_50], xmm6"
          },
          {
            "addr": "147648891",
            "instruction": "lea rcx, [rbp+6A0h+var_80]"
          },
          {
            "addr": "147648898",
            "instruction": "call sub_1408AF1B0",
            "refs": [
              {
                "addr": "0x1408af1b0",
                "name": "sub_1408AF1B0"
              }
            ]
          },
          {
            "addr": "14764889d",
            "instruction": "movaps xmm6, [rsp+70h+var_50]"
          },
          {
            "addr": "1476488a2",
            "instruction": "add rsp, 38h"
          },
          {
            "addr": "1476488a6",
            "instruction": "pop rbx"
          },
          {
            "addr": "1476488a7",
            "instruction": "pop rdi"
          },
          {
            "addr": "1476488a8",
            "instruction": "pop rsi"
          },
          {
            "addr": "1476488a9",
            "instruction": "pop r12"
          },
          {
            "addr": "1476488ab",
            "instruction": "pop r13"
          },
          {
            "addr": "1476488ad",
            "instruction": "pop r14"
          },
          {
            "addr": "1476488af",
            "instruction": "pop r15"
          },
          {
            "addr": "1476488b1",
            "instruction": "pop rbp"
          },
          {
            "addr": "1476488b2",
            "instruction": "retn"
          },
          {
            "addr": "1476488c0",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_1476488C0"
          },
          {
            "addr": "1476488c5",
            "instruction": "push rbp"
          },
          {
            "addr": "1476488c6",
            "instruction": "push r15"
          },
          {
            "addr": "1476488c8",
            "instruction": "push r14"
          },
          {
            "addr": "1476488ca",
            "instruction": "push r13"
          },
          {
            "addr": "1476488cc",
            "instruction": "push r12"
          },
          {
            "addr": "1476488ce",
            "instruction": "push rsi"
          },
          {
            "addr": "1476488cf",
            "instruction": "push rdi"
          },
          {
            "addr": "1476488d0",
            "instruction": "push rbx"
          },
          {
            "addr": "1476488d1",
            "instruction": "sub rsp, 38h"
          },
          {
            "addr": "1476488d5",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "1476488dc",
            "instruction": "movaps [rsp+70h+var_50], xmm6"
          },
          {
            "addr": "1476488e1",
            "instruction": "mov rcx, [rbp+6A0h+var_68]"
          },
          {
            "addr": "1476488e8",
            "instruction": "call sub_1408AF1B0",
            "refs": [
              {
                "addr": "0x1408af1b0",
                "name": "sub_1408AF1B0"
              }
            ]
          },
          {
            "addr": "1476488ed",
            "instruction": "movaps xmm6, [rsp+70h+var_50]"
          },
          {
            "addr": "1476488f2",
            "instruction": "add rsp, 38h"
          },
          {
            "addr": "1476488f6",
            "instruction": "pop rbx"
          },
          {
            "addr": "1476488f7",
            "instruction": "pop rdi"
          },
          {
            "addr": "1476488f8",
            "instruction": "pop rsi"
          },
          {
            "addr": "1476488f9",
            "instruction": "pop r12"
          },
          {
            "addr": "1476488fb",
            "instruction": "pop r13"
          },
          {
            "addr": "1476488fd",
            "instruction": "pop r14"
          },
          {
            "addr": "1476488ff",
            "instruction": "pop r15"
          },
          {
            "addr": "147648901",
            "instruction": "pop rbp"
          },
          {
            "addr": "147648902",
            "instruction": "retn"
          }
        ],
        "stack_frame": [
          {
            "name": "var_778",
            "offset": "0xf0",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_710",
            "offset": "0x158",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_700",
            "offset": "0x168",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_6F8",
            "offset": "0x170",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_640",
            "offset": "0x228",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_630",
            "offset": "0x238",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_4B0",
            "offset": "0x3b8",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_430",
            "offset": "0x438",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "Src",
            "offset": "0x440",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_420",
            "offset": "0x448",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_370",
            "offset": "0x4f8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_360",
            "offset": "0x508",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_1E0",
            "offset": "0x688",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_160",
            "offset": "0x708",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_158",
            "offset": "0x710",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_150",
            "offset": "0x718",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_118",
            "offset": "0x750",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_110",
            "offset": "0x758",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_108",
            "offset": "0x760",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_100",
            "offset": "0x768",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_F8",
            "offset": "0x770",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_E8",
            "offset": "0x780",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_E0",
            "offset": "0x788",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_D8",
            "offset": "0x790",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_D0",
            "offset": "0x798",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_C8",
            "offset": "0x7a0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_C0",
            "offset": "0x7a8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_B8",
            "offset": "0x7b0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_B0",
            "offset": "0x7b8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_A0",
            "offset": "0x7c8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_98",
            "offset": "0x7d0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_90",
            "offset": "0x7d8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_80",
            "offset": "0x7e8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_68",
            "offset": "0x800",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_60",
            "offset": "0x808",
            "size": "0x8",
            "type": "void *"
          },
          {
            "name": "var_58",
            "offset": "0x810",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_50",
            "offset": "0x818",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "__saved_registers",
            "offset": "0x868",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "__return_address",
            "offset": "0x870",
            "size": "0x8",
            "type": "_UNKNOWN *"
          },
          {
            "name": "arg_8",
            "offset": "0x880",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "arg_20",
            "offset": "0x898",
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
            "type": "const void *"
          },
          {
            "name": "arg2",
            "type": "__int64"
          },
          {
            "name": "arg3",
            "type": "__int64"
          },
          {
            "name": "arg4",
            "type": "__int64"
          }
        ]
      },
      "instruction_count": 137,
      "total_instructions": null,
      "cursor": {
        "done": true
      }
    }
  ]
}
```
