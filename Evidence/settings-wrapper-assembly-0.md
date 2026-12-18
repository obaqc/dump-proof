# RequestNetworkSettings wrapper assembly capture

Windows Client 26.70.i64; AMD64; session ab1c78d6; 2026-12-17. Offset 0; inspect cursor for completeness.

```json
{
  "assembly": {
    "addr": "0x146C7CC50",
    "asm": {
      "name": "sub_146C7CC50",
      "start_ea": "0x146c7cc50",
      "segment": ".text",
      "lines": [
        {
          "addr": "146c7cc50",
          "instruction": "push rbp",
          "label": "sub_146C7CC50"
        },
        {
          "addr": "146c7cc51",
          "instruction": "push r14"
        },
        {
          "addr": "146c7cc53",
          "instruction": "push rsi"
        },
        {
          "addr": "146c7cc54",
          "instruction": "push rdi"
        },
        {
          "addr": "146c7cc55",
          "instruction": "push rbx"
        },
        {
          "addr": "146c7cc56",
          "instruction": "sub rsp, 170h"
        },
        {
          "addr": "146c7cc5d",
          "instruction": "lea rbp, [rsp+80h]"
        },
        {
          "addr": "146c7cc65",
          "instruction": "movaps [rbp+110h+var_30], xmm6"
        },
        {
          "addr": "146c7cc6c",
          "instruction": "mov [rbp+110h+var_38], 0FFFFFFFFFFFFFFFEh"
        },
        {
          "addr": "146c7cc77",
          "instruction": "mov rdi, r8"
        },
        {
          "addr": "146c7cc7a",
          "instruction": "mov rsi, rdx"
        },
        {
          "addr": "146c7cc7d",
          "instruction": "mov rax, [rcx]"
        },
        {
          "addr": "146c7cc80",
          "instruction": "mov rax, [rax+80h]"
        },
        {
          "addr": "146c7cc87",
          "instruction": "lea rdx, [rbp+110h+var_C8]"
        },
        {
          "addr": "146c7cc8b",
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
          "addr": "146c7cc91",
          "instruction": "movzx eax, [rbp+110h+var_88]"
        },
        {
          "addr": "146c7cc98",
          "instruction": "mov [rbp+110h+var_40], al"
        },
        {
          "addr": "146c7cc9e",
          "instruction": "test al, al"
        },
        {
          "addr": "146c7cca0",
          "instruction": "jz short loc_146C7CCC3",
          "refs": [
            {
              "addr": "0x146c7ccc3",
              "name": "loc_146C7CCC3"
            }
          ]
        },
        {
          "addr": "146c7cca2",
          "instruction": "cmp byte ptr [rdi+40h], 0"
        },
        {
          "addr": "146c7cca6",
          "instruction": "jnz loc_146C7CE14",
          "refs": [
            {
              "addr": "0x146c7ce14",
              "name": "loc_146C7CE14"
            }
          ]
        },
        {
          "addr": "146c7ccac",
          "instruction": "mov rax, [rdi+30h]"
        },
        {
          "addr": "146c7ccb0",
          "instruction": "cmp rax, [rdi+38h]"
        },
        {
          "addr": "146c7ccb4",
          "instruction": "jnz loc_146C7CE14",
          "refs": [
            {
              "addr": "0x146c7ce14",
              "name": "loc_146C7CE14"
            }
          ]
        },
        {
          "addr": "146c7ccba",
          "instruction": "mov byte ptr [rsi+40h], 1",
          "label": "loc_146C7CCBA"
        },
        {
          "addr": "146c7ccbe",
          "instruction": "jmp loc_146C7CDFC",
          "refs": [
            {
              "addr": "0x146c7cdfc",
              "name": "loc_146C7CDFC"
            }
          ]
        },
        {
          "addr": "146c7ccc3",
          "instruction": "movups xmm0, [rbp+110h+var_C8]",
          "label": "loc_146C7CCC3"
        },
        {
          "addr": "146c7ccc7",
          "instruction": "movups xmm1, [rbp+110h+var_B8]"
        },
        {
          "addr": "146c7cccb",
          "instruction": "movups xmm2, [rbp+110h+var_A8]"
        },
        {
          "addr": "146c7cccf",
          "instruction": "movups xmm3, [rbp+110h+var_98]"
        },
        {
          "addr": "146c7ccd3",
          "instruction": "movaps [rbp+110h+var_80], xmm0"
        },
        {
          "addr": "146c7ccda",
          "instruction": "lea rcx, [rbp+110h+var_B8]"
        },
        {
          "addr": "146c7ccde",
          "instruction": "movaps [rbp+110h+var_70], xmm1"
        },
        {
          "addr": "146c7cce5",
          "instruction": "xorps xmm6, xmm6"
        },
        {
          "addr": "146c7cce8",
          "instruction": "movups [rbp+110h+var_B8], xmm6"
        },
        {
          "addr": "146c7ccec",
          "instruction": "movups [rbp+110h+var_A8], xmm6"
        },
        {
          "addr": "146c7ccf0",
          "instruction": "movaps [rbp+110h+var_60], xmm2"
        },
        {
          "addr": "146c7ccf7",
          "instruction": "movups [rbp+110h+var_98], xmm6"
        },
        {
          "addr": "146c7ccfb",
          "instruction": "movaps [rbp+110h+var_50], xmm3"
        },
        {
          "addr": "146c7cd02",
          "instruction": "call sub_1408D8440",
          "refs": [
            {
              "addr": "0x1408d8440",
              "name": "sub_1408D8440"
            }
          ]
        },
        {
          "addr": "146c7cd07",
          "instruction": "nop"
        },
        {
          "addr": "146c7cd08",
          "instruction": "lea rcx, [rbp+110h+var_80]",
          "label": "loc_146C7CD08"
        },
        {
          "addr": "146c7cd0f",
          "instruction": "call sub_146C7CFF0",
          "refs": [
            {
              "addr": "0x146c7cff0",
              "name": "sub_146C7CFF0"
            }
          ]
        },
        {
          "addr": "146c7cd14",
          "instruction": "nop"
        },
        {
          "addr": "146c7cd15",
          "instruction": "movaps xmm0, [rbp+110h+var_80]"
        },
        {
          "addr": "146c7cd1c",
          "instruction": "movaps xmm1, [rbp+110h+var_70]"
        },
        {
          "addr": "146c7cd23",
          "instruction": "movaps xmm2, [rbp+110h+var_60]"
        },
        {
          "addr": "146c7cd2a",
          "instruction": "movaps xmm3, [rbp+110h+var_50]"
        },
        {
          "addr": "146c7cd31",
          "instruction": "movaps [rbp+110h+var_160], xmm0"
        },
        {
          "addr": "146c7cd35",
          "instruction": "movaps [rbp+110h+var_150], xmm1"
        },
        {
          "addr": "146c7cd39",
          "instruction": "movaps [rbp+110h+var_70], xmm6"
        },
        {
          "addr": "146c7cd40",
          "instruction": "movaps [rbp+110h+var_60], xmm6"
        },
        {
          "addr": "146c7cd47",
          "instruction": "movaps [rbp+110h+var_140], xmm2"
        },
        {
          "addr": "146c7cd4b",
          "instruction": "movaps [rbp+110h+var_50], xmm6"
        },
        {
          "addr": "146c7cd52",
          "instruction": "movaps [rbp+110h+var_130], xmm3"
        },
        {
          "addr": "146c7cd56",
          "instruction": "lea rdx, [rbp+110h+var_160]"
        },
        {
          "addr": "146c7cd5a",
          "instruction": "mov rcx, rsi"
        },
        {
          "addr": "146c7cd5d",
          "instruction": "call sub_1408AF940",
          "refs": [
            {
              "addr": "0x1408af940",
              "name": "sub_1408AF940"
            }
          ]
        },
        {
          "addr": "146c7cd62",
          "instruction": "nop"
        },
        {
          "addr": "146c7cd63",
          "instruction": "test [rbp+110h+var_40], 1",
          "label": "loc_146C7CD63"
        },
        {
          "addr": "146c7cd6a",
          "instruction": "jnz loc_146C7CDFC",
          "refs": [
            {
              "addr": "0x146c7cdfc",
              "name": "loc_146C7CDFC"
            }
          ]
        },
        {
          "addr": "146c7cd70",
          "instruction": "mov rbx, qword ptr [rbp+110h+var_60+8]"
        },
        {
          "addr": "146c7cd77",
          "instruction": "test rbx, rbx"
        },
        {
          "addr": "146c7cd7a",
          "instruction": "jz short loc_146C7CDF0",
          "refs": [
            {
              "addr": "0x146c7cdf0",
              "name": "loc_146C7CDF0"
            }
          ]
        },
        {
          "addr": "146c7cd7c",
          "instruction": "lea rdi, [rbp+110h+var_60+8]"
        },
        {
          "addr": "146c7cd83",
          "instruction": "mov r14, qword ptr [rbp+110h+var_50]"
        },
        {
          "addr": "146c7cd8a",
          "instruction": "cmp rbx, r14"
        },
        {
          "addr": "146c7cd8d",
          "instruction": "jz short loc_146C7CDAB",
          "refs": [
            {
              "addr": "0x146c7cdab",
              "name": "loc_146C7CDAB"
            }
          ]
        },
        {
          "addr": "146c7cd8f",
          "instruction": "nop"
        },
        {
          "addr": "146c7cd90",
          "instruction": "mov rcx, rdi",
          "label": "loc_146C7CD90"
        },
        {
          "addr": "146c7cd93",
          "instruction": "mov rdx, rbx"
        },
        {
          "addr": "146c7cd96",
          "instruction": "call sub_1408D8380",
          "refs": [
            {
              "addr": "0x1408d8380",
              "name": "sub_1408D8380"
            }
          ]
        },
        {
          "addr": "146c7cd9b",
          "instruction": "add rbx, 40h ; '@'"
        },
        {
          "addr": "146c7cd9f",
          "instruction": "cmp rbx, r14"
        },
        {
          "addr": "146c7cda2",
          "instruction": "jnz short loc_146C7CD90",
          "refs": [
            {
              "addr": "0x146c7cd90",
              "name": "loc_146C7CD90"
            }
          ]
        },
        {
          "addr": "146c7cda4",
          "instruction": "mov rbx, qword ptr [rbp+110h+var_60+8]",
          "label": "loc_146C7CDA4"
        },
        {
          "addr": "146c7cdab",
          "instruction": "mov rdx, qword ptr [rbp+110h+var_50+8]",
          "label": "loc_146C7CDAB"
        },
        {
          "addr": "146c7cdb2",
          "instruction": "sub rdx, rbx"
        },
        {
          "addr": "146c7cdb5",
          "instruction": "cmp rdx, 1000h"
        },
        {
          "addr": "146c7cdbc",
          "instruction": "jb short loc_146C7CDDA",
          "refs": [
            {
              "addr": "0x146c7cdda",
              "name": "loc_146C7CDDA"
            }
          ]
        },
        {
          "addr": "146c7cdbe",
          "instruction": "mov rax, [rbx-8]"
        },
        {
          "addr": "146c7cdc2",
          "instruction": "add rbx, 0FFFFFFFFFFFFFFF8h"
        },
        {
          "addr": "146c7cdc6",
          "instruction": "sub rbx, rax"
        },
        {
          "addr": "146c7cdc9",
          "instruction": "cmp rbx, 20h ; ' '"
        },
        {
          "addr": "146c7cdcd",
          "instruction": "jnb loc_146C7CF4B",
          "refs": [
            {
              "addr": "0x146c7cf4b",
              "name": "loc_146C7CF4B"
            }
          ]
        },
        {
          "addr": "146c7cdd3",
          "instruction": "or rdx, 27h"
        },
        {
          "addr": "146c7cdd7",
          "instruction": "mov rbx, rax"
        },
        {
          "addr": "146c7cdda",
          "instruction": "mov rcx, rbx",
          "label": "loc_146C7CDDA"
        },
        {
          "addr": "146c7cddd",
          "instruction": "call sub_1500BAE10",
          "refs": [
            {
              "addr": "0x1500bae10",
              "name": "sub_1500BAE10"
            }
          ]
        },
        {
          "addr": "146c7cde2",
          "instruction": "xorps xmm0, xmm0"
        },
        {
          "addr": "146c7cde5",
          "instruction": "movups xmmword ptr [rdi], xmm0"
        },
        {
          "addr": "146c7cde8",
          "instruction": "mov qword ptr [rdi+10h], 0"
        },
        {
          "addr": "146c7cdf0",
          "instruction": "lea rcx, [rbp+110h+var_70]",
          "label": "loc_146C7CDF0"
        },
        {
          "addr": "146c7cdf7",
          "instruction": "call sub_1408D8440",
          "refs": [
            {
              "addr": "0x1408d8440",
              "name": "sub_1408D8440"
            }
          ]
        },
        {
          "addr": "146c7cdfc",
          "instruction": "mov rax, rsi",
          "label": "loc_146C7CDFC"
        },
        {
          "addr": "146c7cdff",
          "instruction": "movaps xmm6, [rbp+110h+var_30]"
        },
        {
          "addr": "146c7ce06",
          "instruction": "add rsp, 170h"
        },
        {
          "addr": "146c7ce0d",
          "instruction": "pop rbx"
        },
        {
          "addr": "146c7ce0e",
          "instruction": "pop rdi"
        },
        {
          "addr": "146c7ce0f",
          "instruction": "pop rsi"
        },
        {
          "addr": "146c7ce10",
          "instruction": "pop r14"
        },
        {
          "addr": "146c7ce12",
          "instruction": "pop rbp"
        },
        {
          "addr": "146c7ce13",
          "instruction": "retn"
        },
        {
          "addr": "146c7ce14",
          "instruction": "mov [rbp+110h+var_E0], 68h ; 'h'",
          "label": "loc_146C7CE14"
        },
        {
          "addr": "146c7ce1b",
          "instruction": "lea rax, off_1502723F0",
          "refs": [
            {
              "addr": "0x1502723f0",
              "name": "off_1502723F0"
            }
          ]
        },
        {
          "addr": "146c7ce22",
          "instruction": "mov [rbp+110h+var_D8], rax"
        },
        {
          "addr": "146c7ce26",
          "instruction": "mov [rbp+110h+var_D0], 1"
        },
        {
          "addr": "146c7ce2a",
          "instruction": "lea rdi, [rbp+110h+var_80]"
        },
        {
          "addr": "146c7ce31",
          "instruction": "lea rdx, [rbp+110h+var_E0]"
        },
        {
          "addr": "146c7ce35",
          "instruction": "mov rcx, rdi"
        },
        {
          "addr": "146c7ce38",
          "instruction": "call sub_14110F080",
          "refs": [
            {
              "addr": "0x14110f080",
              "name": "sub_14110F080"
            }
          ]
        },
        {
          "addr": "146c7ce3d",
          "instruction": "lea rcx, [rbp+110h+var_C8]"
        },
        {
          "addr": "146c7ce41",
          "instruction": "mov rdx, rdi"
        },
        {
          "addr": "146c7ce44",
          "instruction": "call sub_1408AF940",
          "refs": [
            {
              "addr": "0x1408af940",
              "name": "sub_1408AF940"
            }
          ]
        },
        {
          "addr": "146c7ce49",
          "instruction": "movzx eax, [rbp+110h+var_88]"
        },
        {
          "addr": "146c7ce50",
          "instruction": "mov [rbp+110h+var_40], al"
        },
        {
          "addr": "146c7ce56",
          "instruction": "test al, al"
        },
        {
          "addr": "146c7ce58",
          "instruction": "jnz loc_146C7CCBA",
          "refs": [
            {
              "addr": "0x146c7ccba",
              "name": "loc_146C7CCBA"
            }
          ]
        },
        {
          "addr": "146c7ce5e",
          "instruction": "movups xmm0, [rbp+110h+var_C8]"
        },
        {
          "addr": "146c7ce62",
          "instruction": "movups xmm1, [rbp+110h+var_B8]"
        },
        {
          "addr": "146c7ce66",
          "instruction": "movups xmm2, [rbp+110h+var_A8]"
        },
        {
          "addr": "146c7ce6a",
          "instruction": "movups xmm3, [rbp+110h+var_98]"
        },
        {
          "addr": "146c7ce6e",
          "instruction": "movaps [rbp+110h+var_80], xmm0"
        },
        {
          "addr": "146c7ce75",
          "instruction": "lea rcx, [rbp+110h+var_B8]"
        },
        {
          "addr": "146c7ce79",
          "instruction": "movaps [rbp+110h+var_70], xmm1"
        },
        {
          "addr": "146c7ce80",
          "instruction": "xorps xmm6, xmm6"
        },
        {
          "addr": "146c7ce83",
          "instruction": "movups [rbp+110h+var_B8], xmm6"
        },
        {
          "addr": "146c7ce87",
          "instruction": "movups [rbp+110h+var_A8], xmm6"
        },
        {
          "addr": "146c7ce8b",
          "instruction": "movaps [rbp+110h+var_60], xmm2"
        },
        {
          "addr": "146c7ce92",
          "instruction": "movups [rbp+110h+var_98], xmm6"
        },
        {
          "addr": "146c7ce96",
          "instruction": "movaps [rbp+110h+var_50], xmm3"
        },
        {
          "addr": "146c7ce9d",
          "instruction": "call sub_1408D8440",
          "refs": [
            {
              "addr": "0x1408d8440",
              "name": "sub_1408D8440"
            }
          ]
        },
        {
          "addr": "146c7cea2",
          "instruction": "nop"
        },
        {
          "addr": "146c7cea3",
          "instruction": "lea rcx, [rbp+110h+var_80]",
          "label": "loc_146C7CEA3"
        },
        {
          "addr": "146c7ceaa",
          "instruction": "call sub_146C7CFF0",
          "refs": [
            {
              "addr": "0x146c7cff0",
              "name": "sub_146C7CFF0"
            }
          ]
        },
        {
          "addr": "146c7ceaf",
          "instruction": "nop"
        },
        {
          "addr": "146c7ceb0",
          "instruction": "movaps xmm0, [rbp+110h+var_80]"
        },
        {
          "addr": "146c7ceb7",
          "instruction": "movaps xmm1, [rbp+110h+var_70]"
        },
        {
          "addr": "146c7cebe",
          "instruction": "movaps xmm2, [rbp+110h+var_60]"
        },
        {
          "addr": "146c7cec5",
          "instruction": "movaps xmm3, [rbp+110h+var_50]"
        },
        {
          "addr": "146c7cecc",
          "instruction": "movaps [rbp+110h+var_120], xmm0"
        },
        {
          "addr": "146c7ced0",
          "instruction": "movaps [rbp+110h+var_110], xmm1"
        },
        {
          "addr": "146c7ced4",
          "instruction": "movaps [rbp+110h+var_70], xmm6"
        },
        {
          "addr": "146c7cedb",
          "instruction": "movaps [rbp+110h+var_60], xmm6"
        },
        {
          "addr": "146c7cee2",
          "instruction": "movaps [rbp+110h+var_100], xmm2"
        },
        {
          "addr": "146c7cee6",
          "instruction": "movaps [rbp+110h+var_50], xmm6"
        },
        {
          "addr": "146c7ceed",
          "instruction": "movaps [rbp+110h+var_F0], xmm3"
        },
        {
          "addr": "146c7cef1",
          "instruction": "lea rdx, [rbp+110h+var_120]"
        },
        {
          "addr": "146c7cef5",
          "instruction": "mov rcx, rsi"
        },
        {
          "addr": "146c7cef8",
          "instruction": "call sub_1408AF940",
          "refs": [
            {
              "addr": "0x1408af940",
              "name": "sub_1408AF940"
            }
          ]
        },
        {
          "addr": "146c7cefd",
          "instruction": "nop"
        },
        {
          "addr": "146c7cefe",
          "instruction": "test [rbp+110h+var_40], 1",
          "label": "loc_146C7CEFE"
        },
        {
          "addr": "146c7cf05",
          "instruction": "jnz loc_146C7CDFC",
          "refs": [
            {
              "addr": "0x146c7cdfc",
              "name": "loc_146C7CDFC"
            }
          ]
        },
        {
          "addr": "146c7cf0b",
          "instruction": "mov rbx, qword ptr [rbp+110h+var_60+8]"
        },
        {
          "addr": "146c7cf12",
          "instruction": "test rbx, rbx"
        },
        {
          "addr": "146c7cf15",
          "instruction": "jz loc_146C7CDF0",
          "refs": [
            {
              "addr": "0x146c7cdf0",
              "name": "loc_146C7CDF0"
            }
          ]
        },
        {
          "addr": "146c7cf1b",
          "instruction": "lea rdi, [rbp+110h+var_60+8]"
        },
        {
          "addr": "146c7cf22",
          "instruction": "mov r14, qword ptr [rbp+110h+var_50]"
        },
        {
          "addr": "146c7cf29",
          "instruction": "cmp rbx, r14"
        },
        {
          "addr": "146c7cf2c",
          "instruction": "jz loc_146C7CDAB",
          "refs": [
            {
              "addr": "0x146c7cdab",
              "name": "loc_146C7CDAB"
            }
          ]
        },
        {
          "addr": "146c7cf32",
          "instruction": "mov rcx, rdi",
          "label": "loc_146C7CF32"
        },
        {
          "addr": "146c7cf35",
          "instruction": "mov rdx, rbx"
        },
        {
          "addr": "146c7cf38",
          "instruction": "call sub_1408D8380",
          "refs": [
            {
              "addr": "0x1408d8380",
              "name": "sub_1408D8380"
            }
          ]
        },
        {
          "addr": "146c7cf3d",
          "instruction": "add rbx, 40h ; '@'"
        },
        {
          "addr": "146c7cf41",
          "instruction": "cmp rbx, r14"
        },
        {
          "addr": "146c7cf44",
          "instruction": "jnz short loc_146C7CF32",
          "refs": [
            {
              "addr": "0x146c7cf32",
              "name": "loc_146C7CF32"
            }
          ]
        },
        {
          "addr": "146c7cf46",
          "instruction": "jmp loc_146C7CDA4",
          "refs": [
            {
              "addr": "0x146c7cda4",
              "name": "loc_146C7CDA4"
            }
          ]
        },
        {
          "addr": "146c7cf4b",
          "instruction": "mov [rsp+190h+Reserved], 0; Reserved",
          "label": "loc_146C7CF4B",
          "comments": [
            "Reserved"
          ]
        },
        {
          "addr": "146c7cf54",
          "instruction": "xor ecx, ecx; Expression",
          "comments": [
            "Expression"
          ]
        },
        {
          "addr": "146c7cf56",
          "instruction": "xor edx, edx; FunctionName",
          "comments": [
            "FunctionName"
          ]
        },
        {
          "addr": "146c7cf58",
          "instruction": "xor r8d, r8d; FileName",
          "comments": [
            "FileName"
          ]
        },
        {
          "addr": "146c7cf5b",
          "instruction": "xor r9d, r9d; LineNo",
          "comments": [
            "LineNo"
          ]
        },
        {
          "addr": "146c7cf5e",
          "instruction": "call cs:_invoke_watson",
          "refs": [
            {
              "addr": "0x150cce8d0",
              "name": "_invoke_watson"
            }
          ]
        },
        {
          "addr": "146c7cf70",
          "instruction": "mov [rsp-8+arg_8], rdx",
          "label": "loc_146C7CF70"
        },
        {
          "addr": "146c7cf75",
          "instruction": "push rbp"
        },
        {
          "addr": "146c7cf76",
          "instruction": "push r14"
        },
        {
          "addr": "146c7cf78",
          "instruction": "push rsi"
        },
        {
          "addr": "146c7cf79",
          "instruction": "push rdi"
        },
        {
          "addr": "146c7cf7a",
          "instruction": "push rbx"
        },
        {
          "addr": "146c7cf7b",
          "instruction": "sub rsp, 40h"
        },
        {
          "addr": "146c7cf7f",
          "instruction": "lea rbp, [rdx+80h]"
        },
        {
          "addr": "146c7cf86",
          "instruction": "movaps xmmword ptr [rsp+60h+var_40], xmm6"
        },
        {
          "addr": "146c7cf8b",
          "instruction": "lea rcx, [rbp+110h+var_80]"
        },
        {
          "addr": "146c7cf92",
          "instruction": "call sub_1408BBFE0",
          "refs": [
            {
              "addr": "0x1408bbfe0",
              "name": "sub_1408BBFE0"
            }
          ]
        },
        {
          "addr": "146c7cf97",
          "instruction": "movaps xmm6, xmmword ptr [rsp+60h+var_40]"
        },
        {
          "addr": "146c7cf9c",
          "instruction": "add rsp, 40h"
        },
        {
          "addr": "146c7cfa0",
          "instruction": "pop rbx"
        },
        {
          "addr": "146c7cfa1",
          "instruction": "pop rdi"
        },
        {
          "addr": "146c7cfa2",
          "instruction": "pop rsi"
        },
        {
          "addr": "146c7cfa3",
          "instruction": "pop r14"
        },
        {
          "addr": "146c7cfa5",
          "instruction": "pop rbp"
        },
        {
          "addr": "146c7cfa6",
          "instruction": "retn"
        },
        {
          "addr": "146c7cfb0",
          "instruction": "mov [rsp-8+arg_8], rdx",
          "label": "loc_146C7CFB0"
        },
        {
          "addr": "146c7cfb5",
          "instruction": "push rbp"
        },
        {
          "addr": "146c7cfb6",
          "instruction": "push r14"
        },
        {
          "addr": "146c7cfb8",
          "instruction": "push rsi"
        },
        {
          "addr": "146c7cfb9",
          "instruction": "push rdi"
        },
        {
          "addr": "146c7cfba",
          "instruction": "push rbx"
        },
        {
          "addr": "146c7cfbb",
          "instruction": "sub rsp, 40h"
        },
        {
          "addr": "146c7cfbf",
          "instruction": "lea rbp, [rdx+80h]"
        },
        {
          "addr": "146c7cfc6",
          "instruction": "movaps xmmword ptr [rsp+60h+var_40], xmm6"
        },
        {
          "addr": "146c7cfcb",
          "instruction": "lea rcx, [rbp+110h+var_80]"
        },
        {
          "addr": "146c7cfd2",
          "instruction": "call sub_1408BBFE0",
          "refs": [
            {
              "addr": "0x1408bbfe0",
              "name": "sub_1408BBFE0"
            }
          ]
        },
        {
          "addr": "146c7cfd7",
          "instruction": "movaps xmm6, xmmword ptr [rsp+60h+var_40]"
        },
        {
          "addr": "146c7cfdc",
          "instruction": "add rsp, 40h"
        },
        {
          "addr": "146c7cfe0",
          "instruction": "pop rbx"
        },
        {
          "addr": "146c7cfe1",
          "instruction": "pop rdi"
        },
        {
          "addr": "146c7cfe2",
          "instruction": "pop rsi"
        },
        {
          "addr": "146c7cfe3",
          "instruction": "pop r14"
        },
        {
          "addr": "146c7cfe5",
          "instruction": "pop rbp"
        },
        {
          "addr": "146c7cfe6",
          "instruction": "retn"
        }
      ],
      "stack_frame": [
        {
          "name": "Reserved",
          "offset": "0x68",
          "size": "0x8",
          "type": "uintptr_t"
        },
        {
          "name": "var_160",
          "offset": "0x78",
          "size": "0x10",
          "type": "_OWORD"
        },
        {
          "name": "var_150",
          "offset": "0x88",
          "size": "0x10",
          "type": "_OWORD"
        },
        {
          "name": "var_140",
          "offset": "0x98",
          "size": "0x10",
          "type": "_OWORD"
        },
        {
          "name": "var_130",
          "offset": "0xa8",
          "size": "0x10",
          "type": "_OWORD"
        },
        {
          "name": "var_120",
          "offset": "0xb8",
          "size": "0x10",
          "type": "_OWORD"
        },
        {
          "name": "var_110",
          "offset": "0xc8",
          "size": "0x10",
          "type": "_OWORD"
        },
        {
          "name": "var_100",
          "offset": "0xd8",
          "size": "0x10",
          "type": "_OWORD"
        },
        {
          "name": "var_F0",
          "offset": "0xe8",
          "size": "0x10",
          "type": "_OWORD"
        },
        {
          "name": "var_E0",
          "offset": "0xf8",
          "size": "0x4",
          "type": "_DWORD"
        },
        {
          "name": "var_D8",
          "offset": "0x100",
          "size": "0x8",
          "type": "_QWORD"
        },
        {
          "name": "var_D0",
          "offset": "0x108",
          "size": "0x1",
          "type": "_BYTE"
        },
        {
          "name": "var_C8",
          "offset": "0x110",
          "size": "0x10",
          "type": "_OWORD"
        },
        {
          "name": "var_B8",
          "offset": "0x120",
          "size": "0x10",
          "type": "_OWORD"
        },
        {
          "name": "var_A8",
          "offset": "0x130",
          "size": "0x10",
          "type": "_OWORD"
        },
        {
          "name": "var_98",
          "offset": "0x140",
          "size": "0x10",
          "type": "_OWORD"
        },
        {
          "name": "var_88",
          "offset": "0x150",
          "size": "0x1",
          "type": "_BYTE"
        },
        {
          "name": "var_80",
          "offset": "0x158",
          "size": "0x10",
          "type": "_OWORD"
        },
        {
          "name": "var_70",
          "offset": "0x168",
          "size": "0x10",
          "type": "_OWORD"
        },
        {
          "name": "var_60",
          "offset": "0x178",
          "size": "0x10",
          "type": "_OWORD"
        },
        {
          "name": "var_50",
          "offset": "0x188",
          "size": "0x10",
          "type": "_OWORD"
        },
        {
          "name": "var_40",
          "offset": "0x198",
          "size": "0x1",
          "type": "_BYTE"
        },
        {
          "name": "var_38",
          "offset": "0x1a0",
          "size": "0x8",
          "type": "_QWORD"
        },
        {
          "name": "var_30",
          "offset": "0x1a8",
          "size": "0x10",
          "type": "_OWORD"
        },
        {
          "name": "__saved_registers",
          "offset": "0x1d8",
          "size": "0x8",
          "type": "_QWORD"
        },
        {
          "name": "__return_address",
          "offset": "0x1e0",
          "size": "0x8",
          "type": "_UNKNOWN *"
        },
        {
          "name": "arg_8",
          "offset": "0x1f0",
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
          "type": "__int64"
        },
        {
          "name": "arg2",
          "type": "__int64"
        }
      ]
    },
    "instruction_count": 211,
    "total_instructions": null,
    "cursor": {
      "done": true
    }
  }
}
```
