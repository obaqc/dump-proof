# Login dispatch adapter

Windows Client 26.70.i64; AMD64; session ab1c78d6. Actual assembly lengths checked below.

```json
{
  "pseudocode": {
    "addr": "0x142B96330",
    "code": "unsigned __int64 __fastcall sub_142B96330(__int64 a1, __int64 a2, __int64 a3, __int64 *a4)\n{\n  __int64 v5; // rax\n  __int64 v6; // r8\n  __int64 v7; // r8\n  unsigned __int64 result; // rax\n  _BYTE v9[32]; // [rsp+0h] [rbp-38h] BYREF\n  __int128 v10; // [rsp+20h] [rbp-18h] BYREF\n  __int64 v11; // [rsp+30h] [rbp-8h]\n\n  v5 = *a4; /*0x142b96346*/\n  v10 = 0; /*0x142b9634c*/\n  v6 = a4[1]; /*0x142b96351*/\n  if ( v6 ) /*0x142b96358*/\n  {\n    _InterlockedIncrement((volatile signed __int32 *)(v6 + 8)); /*0x142b9635a*/\n    v7 = a4[1]; /*0x142b9635f*/\n  }\n  else\n  {\n    v7 = 0; /*0x142b96365*/\n  }\n  *(_QWORD *)&v10 = v5; /*0x142b96368*/\n  *((_QWORD *)&v10 + 1) = v7; /*0x142b9636d*/\n  (*(void (__fastcall **)(__int64, __int64, __int128 *))(*(_QWORD *)a3 + 2104LL))(a3, a2, &v10); /*0x142b96381*/\n  result = (unsigned __int64)v9 ^ v11; /*0x142b9638c*/\n  if ( _security_cookie != ((unsigned __int64)v9 ^ v11) ) /*0x142b96399*/\n    JUMPOUT(0x142B963ADLL); /*0x142b963ad*/\n  return result; /*0x142b9639b*/\n}",
    "refs": [
      {
        "addr": "0x1538c5280",
        "name": "__security_cookie"
      }
    ]
  },
  "assembly": {
    "addr": "0x142B96330",
    "asm": {
      "name": "sub_142B96330",
      "start_ea": "0x142b96330",
      "segment": ".text",
      "lines": [
        {
          "addr": "142b96330",
          "instruction": "sub rsp, 38h",
          "label": "sub_142B96330"
        },
        {
          "addr": "142b96334",
          "instruction": "mov rcx, r8"
        },
        {
          "addr": "142b96337",
          "instruction": "mov rax, cs:__security_cookie",
          "refs": [
            {
              "addr": "0x1538c5280",
              "name": "__security_cookie"
            }
          ]
        },
        {
          "addr": "142b9633e",
          "instruction": "xor rax, rsp"
        },
        {
          "addr": "142b96341",
          "instruction": "mov [rsp+38h+var_8], rax"
        },
        {
          "addr": "142b96346",
          "instruction": "mov rax, [r9]"
        },
        {
          "addr": "142b96349",
          "instruction": "xorps xmm0, xmm0"
        },
        {
          "addr": "142b9634c",
          "instruction": "movaps [rsp+38h+var_18], xmm0"
        },
        {
          "addr": "142b96351",
          "instruction": "mov r8, [r9+8]"
        },
        {
          "addr": "142b96355",
          "instruction": "test r8, r8"
        },
        {
          "addr": "142b96358",
          "instruction": "jz short loc_142B96365",
          "refs": [
            {
              "addr": "0x142b96365",
              "name": "loc_142B96365"
            }
          ]
        },
        {
          "addr": "142b9635a",
          "instruction": "lock inc dword ptr [r8+8]"
        },
        {
          "addr": "142b9635f",
          "instruction": "mov r8, [r9+8]"
        },
        {
          "addr": "142b96363",
          "instruction": "jmp short loc_142B96368",
          "refs": [
            {
              "addr": "0x142b96368",
              "name": "loc_142B96368"
            }
          ]
        },
        {
          "addr": "142b96365",
          "instruction": "xor r8d, r8d",
          "label": "loc_142B96365"
        },
        {
          "addr": "142b96368",
          "instruction": "mov qword ptr [rsp+38h+var_18], rax",
          "label": "loc_142B96368"
        },
        {
          "addr": "142b9636d",
          "instruction": "mov qword ptr [rsp+38h+var_18+8], r8"
        },
        {
          "addr": "142b96372",
          "instruction": "mov rax, [rcx]"
        },
        {
          "addr": "142b96375",
          "instruction": "mov rax, [rax+838h]"
        },
        {
          "addr": "142b9637c",
          "instruction": "lea r8, [rsp+38h+var_18]"
        },
        {
          "addr": "142b96381",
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
          "addr": "142b96387",
          "instruction": "mov rax, [rsp+38h+var_8]"
        },
        {
          "addr": "142b9638c",
          "instruction": "xor rax, rsp"
        },
        {
          "addr": "142b9638f",
          "instruction": "mov rcx, cs:__security_cookie",
          "refs": [
            {
              "addr": "0x1538c5280",
              "name": "__security_cookie"
            }
          ]
        },
        {
          "addr": "142b96396",
          "instruction": "cmp rcx, rax"
        },
        {
          "addr": "142b96399",
          "instruction": "jnz short loc_142B963A0",
          "refs": [
            {
              "addr": "0x142b963a0",
              "name": "loc_142B963A0"
            }
          ]
        },
        {
          "addr": "142b9639b",
          "instruction": "add rsp, 38h"
        },
        {
          "addr": "142b9639f",
          "instruction": "retn"
        },
        {
          "addr": "142b963a0",
          "instruction": "mov rcx, [rsp+38h+var_8]",
          "label": "loc_142B963A0"
        },
        {
          "addr": "142b963a5",
          "instruction": "xor rcx, rsp; StackCookie",
          "comments": [
            "StackCookie"
          ]
        },
        {
          "addr": "142b963a8",
          "instruction": "call __security_check_cookie",
          "refs": [
            {
              "addr": "0x1500c4870",
              "name": "__security_check_cookie"
            }
          ]
        }
      ],
      "stack_frame": [
        {
          "name": "var_18",
          "offset": "0x20",
          "size": "0x10",
          "type": "_OWORD"
        },
        {
          "name": "var_8",
          "offset": "0x30",
          "size": "0x8",
          "type": "_QWORD"
        },
        {
          "name": "__return_address",
          "offset": "0x38",
          "size": "0x8",
          "type": "_UNKNOWN *"
        }
      ],
      "return_type": "unsigned __int64",
      "arguments": [
        {
          "name": "arg0",
          "type": "__int64"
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
          "type": "__int64 *"
        }
      ]
    },
    "instruction_count": 31,
    "total_instructions": null,
    "cursor": {
      "done": true
    }
  }
}
```
