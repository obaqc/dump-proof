# NetherNet assembly 0x14298ACD0 offset 0

Windows Client 26.70.i64; AMD64; session ab1c78d6; 2026-12-18. Actual lines 153; declared 153.

```json
{
  "addr": "0x14298ACD0",
  "asm": {
    "name": "sub_14298ACD0",
    "start_ea": "0x14298acd0",
    "segment": ".text",
    "lines": [
      {
        "addr": "14298acd0",
        "instruction": "push rbp",
        "label": "sub_14298ACD0"
      },
      {
        "addr": "14298acd1",
        "instruction": "push r14"
      },
      {
        "addr": "14298acd3",
        "instruction": "push rsi"
      },
      {
        "addr": "14298acd4",
        "instruction": "push rdi"
      },
      {
        "addr": "14298acd5",
        "instruction": "push rbx"
      },
      {
        "addr": "14298acd6",
        "instruction": "sub rsp, 0E0h"
      },
      {
        "addr": "14298acdd",
        "instruction": "lea rbp, [rsp+80h]"
      },
      {
        "addr": "14298ace5",
        "instruction": "mov [rbp+80h+var_28], 0FFFFFFFFFFFFFFFEh"
      },
      {
        "addr": "14298aced",
        "instruction": "mov rsi, rcx"
      },
      {
        "addr": "14298acf0",
        "instruction": "mov rcx, [rcx+0B8h]"
      },
      {
        "addr": "14298acf7",
        "instruction": "test rcx, rcx"
      },
      {
        "addr": "14298acfa",
        "instruction": "jz short loc_14298AD0B",
        "refs": [
          {
            "addr": "0x14298ad0b",
            "name": "loc_14298AD0B"
          }
        ]
      },
      {
        "addr": "14298acfc",
        "instruction": "mov rax, [rcx]"
      },
      {
        "addr": "14298acff",
        "instruction": "mov rax, [rax+70h]"
      },
      {
        "addr": "14298ad03",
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
        "addr": "14298ad09",
        "instruction": "jmp short loc_14298AD10",
        "refs": [
          {
            "addr": "0x14298ad10",
            "name": "loc_14298AD10"
          }
        ]
      },
      {
        "addr": "14298ad0b",
        "instruction": "mov eax, 3",
        "label": "loc_14298AD0B"
      },
      {
        "addr": "14298ad10",
        "instruction": "lea rdi, [rsi-30h]",
        "label": "loc_14298AD10"
      },
      {
        "addr": "14298ad14",
        "instruction": "mov ecx, [rsi+0B0h]"
      },
      {
        "addr": "14298ad1a",
        "instruction": "mov [rsi+0B0h], eax"
      },
      {
        "addr": "14298ad20",
        "instruction": "cmp eax, 3"
      },
      {
        "addr": "14298ad23",
        "instruction": "jnz loc_14298AEB2",
        "refs": [
          {
            "addr": "0x14298aeb2",
            "name": "loc_14298AEB2"
          }
        ]
      },
      {
        "addr": "14298ad29",
        "instruction": "cmp ecx, 3"
      },
      {
        "addr": "14298ad2c",
        "instruction": "jz loc_14298AEB2",
        "refs": [
          {
            "addr": "0x14298aeb2",
            "name": "loc_14298AEB2"
          }
        ]
      },
      {
        "addr": "14298ad32",
        "instruction": "mov rcx, [rsi+0B8h]"
      },
      {
        "addr": "14298ad39",
        "instruction": "test rcx, rcx"
      },
      {
        "addr": "14298ad3c",
        "instruction": "jz short loc_14298ADBA",
        "refs": [
          {
            "addr": "0x14298adba",
            "name": "loc_14298ADBA"
          }
        ]
      },
      {
        "addr": "14298ad3e",
        "instruction": "mov rax, [rcx]"
      },
      {
        "addr": "14298ad41",
        "instruction": "mov rax, [rax+78h]"
      },
      {
        "addr": "14298ad45",
        "instruction": "lea rdx, [rbp+80h+var_78]"
      },
      {
        "addr": "14298ad49",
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
        "addr": "14298ad4f",
        "instruction": "cmp [rbp+80h+var_78], 0"
      },
      {
        "addr": "14298ad53",
        "instruction": "jz short loc_14298ADC4",
        "refs": [
          {
            "addr": "0x14298adc4",
            "name": "loc_14298ADC4"
          }
        ]
      },
      {
        "addr": "14298ad55",
        "instruction": "mov edx, [rbp+80h+var_50]"
      },
      {
        "addr": "14298ad58",
        "instruction": "mov r14d, [rbp+80h+var_4C]"
      },
      {
        "addr": "14298ad5c",
        "instruction": "mov eax, edx"
      },
      {
        "addr": "14298ad5e",
        "instruction": "xor eax, 4"
      },
      {
        "addr": "14298ad61",
        "instruction": "mov ecx, r14d"
      },
      {
        "addr": "14298ad64",
        "instruction": "and ecx, 1FFFFh"
      },
      {
        "addr": "14298ad6a",
        "instruction": "xor ecx, 1000Ch"
      },
      {
        "addr": "14298ad70",
        "instruction": "or ecx, eax"
      },
      {
        "addr": "14298ad72",
        "instruction": "jnz short loc_14298ADCB",
        "refs": [
          {
            "addr": "0x14298adcb",
            "name": "loc_14298ADCB"
          }
        ]
      },
      {
        "addr": "14298ad74",
        "instruction": "mov qword ptr [rbp+80h+var_B8], 0"
      },
      {
        "addr": "14298ad7c",
        "instruction": "lea rax, [rbp+80h+var_48]"
      },
      {
        "addr": "14298ad80",
        "instruction": "mov qword ptr [rbp+80h+var_B8+8], rax"
      },
      {
        "addr": "14298ad84",
        "instruction": "lea rax, aDatachannelWas; \"DataChannel was closed by remote peer\"",
        "refs": [
          {
            "addr": "0x15085449e",
            "name": "aDatachannelWas",
            "string": "DataChannel was closed by remote peer"
          }
        ]
      },
      {
        "addr": "14298ad8b",
        "instruction": "mov [rbp+80h+var_38], rax"
      },
      {
        "addr": "14298ad8f",
        "instruction": "mov [rbp+80h+var_30], 25h ; '%'"
      },
      {
        "addr": "14298ad97",
        "instruction": "mov rax, [rdi]"
      },
      {
        "addr": "14298ad9a",
        "instruction": "mov rax, [rax+40h]"
      },
      {
        "addr": "14298ad9e",
        "instruction": "lea r8, [rbp+80h+var_38]",
        "label": "loc_14298AD9E"
      },
      {
        "addr": "14298ada2",
        "instruction": "lea r9, [rbp+80h+var_B8]"
      },
      {
        "addr": "14298ada6",
        "instruction": "mov rcx, rdi"
      },
      {
        "addr": "14298ada9",
        "instruction": "mov edx, 4"
      },
      {
        "addr": "14298adae",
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
        "addr": "14298adb4",
        "instruction": "nop"
      },
      {
        "addr": "14298adb5",
        "instruction": "jmp loc_14298AE56",
        "refs": [
          {
            "addr": "0x14298ae56",
            "name": "loc_14298AE56"
          }
        ]
      },
      {
        "addr": "14298adba",
        "instruction": "mov ebx, 20h ; ' '",
        "label": "loc_14298ADBA"
      },
      {
        "addr": "14298adbf",
        "instruction": "jmp loc_14298AE96",
        "refs": [
          {
            "addr": "0x14298ae96",
            "name": "loc_14298AE96"
          }
        ]
      },
      {
        "addr": "14298adc4",
        "instruction": "xor ebx, ebx",
        "label": "loc_14298ADC4"
      },
      {
        "addr": "14298adc6",
        "instruction": "jmp loc_14298AE5B",
        "refs": [
          {
            "addr": "0x14298ae5b",
            "name": "loc_14298AE5B"
          }
        ]
      },
      {
        "addr": "14298adcb",
        "instruction": "lea rcx, [rbp+80h+var_D8]",
        "label": "loc_14298ADCB"
      },
      {
        "addr": "14298adcf",
        "instruction": "call sub_14007BFB0",
        "refs": [
          {
            "addr": "0x14007bfb0",
            "name": "sub_14007BFB0"
          }
        ]
      },
      {
        "addr": "14298add4",
        "instruction": "nop"
      },
      {
        "addr": "14298add5",
        "instruction": "lea rcx, [rbp+80h+var_78]"
      },
      {
        "addr": "14298add9",
        "instruction": "call sub_14007BE50",
        "refs": [
          {
            "addr": "0x14007be50",
            "name": "sub_14007BE50"
          }
        ]
      },
      {
        "addr": "14298adde",
        "instruction": "nop"
      },
      {
        "addr": "14298addf",
        "instruction": "mov rbx, rax"
      },
      {
        "addr": "14298ade2",
        "instruction": "mov edx, [rbp+80h+var_78]"
      },
      {
        "addr": "14298ade5",
        "instruction": "lea rcx, [rbp+80h+var_C8]"
      },
      {
        "addr": "14298ade9",
        "instruction": "call sub_14007BF90",
        "refs": [
          {
            "addr": "0x14007bf90",
            "name": "sub_14007BF90"
          }
        ]
      },
      {
        "addr": "14298adee",
        "instruction": "nop"
      },
      {
        "addr": "14298adef",
        "instruction": "mov eax, r14d"
      },
      {
        "addr": "14298adf2",
        "instruction": "shl eax, 0Fh"
      },
      {
        "addr": "14298adf5",
        "instruction": "sar eax, 1Fh"
      },
      {
        "addr": "14298adf8",
        "instruction": "and eax, r14d"
      },
      {
        "addr": "14298adfb",
        "instruction": "movzx eax, ax"
      },
      {
        "addr": "14298adfe",
        "instruction": "movups xmm0, [rbp+80h+var_C8]"
      },
      {
        "addr": "14298ae02",
        "instruction": "movups [rbp+80h+var_B8], xmm0"
      },
      {
        "addr": "14298ae06",
        "instruction": "mov [rbp+80h+var_A8], rbx"
      },
      {
        "addr": "14298ae0a",
        "instruction": "movups xmm0, [rbp+80h+var_D8]"
      },
      {
        "addr": "14298ae0e",
        "instruction": "movups [rbp+80h+var_98], xmm0"
      },
      {
        "addr": "14298ae12",
        "instruction": "mov [rbp+80h+var_88], eax"
      },
      {
        "addr": "14298ae15",
        "instruction": "mov [rbp+80h+var_48], 1DCDh"
      },
      {
        "addr": "14298ae1d",
        "instruction": "lea rax, [rbp+80h+var_B8]"
      },
      {
        "addr": "14298ae21",
        "instruction": "mov [rbp+80h+var_40], rax"
      },
      {
        "addr": "14298ae25",
        "instruction": "lea rax, aDatachannelClo; \"DataChannel closed unexpectedly! RTCErr\"...",
        "refs": [
          {
            "addr": "0x1507e00f0",
            "name": "aDatachannelClo",
            "string": "DataChannel closed unexpectedly! RTCErrorType: {}, Message: {}, RTCErrorDetailType: {}, SCTP code: {}"
          }
        ]
      },
      {
        "addr": "14298ae2c",
        "instruction": "mov [rbp+80h+var_38], rax"
      },
      {
        "addr": "14298ae30",
        "instruction": "mov [rbp+80h+var_30], 65h ; 'e'"
      },
      {
        "addr": "14298ae38",
        "instruction": "mov rax, [rdi]"
      },
      {
        "addr": "14298ae3b",
        "instruction": "mov rax, [rax+40h]"
      },
      {
        "addr": "14298ae3f",
        "instruction": "lea r8, [rbp+80h+var_38]"
      },
      {
        "addr": "14298ae43",
        "instruction": "lea r9, [rbp+80h+var_48]"
      },
      {
        "addr": "14298ae47",
        "instruction": "mov rcx, rdi"
      },
      {
        "addr": "14298ae4a",
        "instruction": "mov edx, 2"
      },
      {
        "addr": "14298ae4f",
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
        "addr": "14298ae55",
        "instruction": "nop"
      },
      {
        "addr": "14298ae56",
        "instruction": "mov ebx, 20h ; ' '",
        "label": "loc_14298AE56"
      },
      {
        "addr": "14298ae5b",
        "instruction": "mov rax, [rbp+80h+var_58]",
        "label": "loc_14298AE5B"
      },
      {
        "addr": "14298ae5f",
        "instruction": "cmp rax, 10h"
      },
      {
        "addr": "14298ae63",
        "instruction": "jb short loc_14298AE96",
        "refs": [
          {
            "addr": "0x14298ae96",
            "name": "loc_14298AE96"
          }
        ]
      },
      {
        "addr": "14298ae65",
        "instruction": "mov rcx, [rbp+80h+var_70]"
      },
      {
        "addr": "14298ae69",
        "instruction": "lea rdx, [rax+1]"
      },
      {
        "addr": "14298ae6d",
        "instruction": "cmp rdx, 1000h"
      },
      {
        "addr": "14298ae74",
        "instruction": "jb short loc_14298AE91",
        "refs": [
          {
            "addr": "0x14298ae91",
            "name": "loc_14298AE91"
          }
        ]
      },
      {
        "addr": "14298ae76",
        "instruction": "mov r8, [rcx-8]"
      },
      {
        "addr": "14298ae7a",
        "instruction": "add rcx, 0FFFFFFFFFFFFFFF8h"
      },
      {
        "addr": "14298ae7e",
        "instruction": "sub rcx, r8"
      },
      {
        "addr": "14298ae81",
        "instruction": "cmp rcx, 20h ; ' '"
      },
      {
        "addr": "14298ae85",
        "instruction": "jnb short loc_14298AEC7",
        "refs": [
          {
            "addr": "0x14298aec7",
            "name": "loc_14298AEC7"
          }
        ]
      },
      {
        "addr": "14298ae87",
        "instruction": "add rax, 28h ; '('"
      },
      {
        "addr": "14298ae8b",
        "instruction": "mov rdx, rax"
      },
      {
        "addr": "14298ae8e",
        "instruction": "mov rcx, r8"
      },
      {
        "addr": "14298ae91",
        "instruction": "call sub_1500BAE10",
        "label": "loc_14298AE91",
        "refs": [
          {
            "addr": "0x1500bae10",
            "name": "sub_1500BAE10"
          }
        ]
      },
      {
        "addr": "14298ae96",
        "instruction": "mov dword ptr [rbp+80h+var_B8], ebx",
        "label": "loc_14298AE96"
      },
      {
        "addr": "14298ae99",
        "instruction": "mov rax, [rsi+8]"
      },
      {
        "addr": "14298ae9d",
        "instruction": "add rsi, 8"
      },
      {
        "addr": "14298aea1",
        "instruction": "mov rax, [rax+10h]"
      },
      {
        "addr": "14298aea5",
        "instruction": "lea rdx, [rbp+80h+var_B8]"
      },
      {
        "addr": "14298aea9",
        "instruction": "mov rcx, rsi"
      },
      {
        "addr": "14298aeac",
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
        "addr": "14298aeb2",
        "instruction": "mov rcx, rdi",
        "label": "loc_14298AEB2"
      },
      {
        "addr": "14298aeb5",
        "instruction": "add rsp, 0E0h"
      },
      {
        "addr": "14298aebc",
        "instruction": "pop rbx"
      },
      {
        "addr": "14298aebd",
        "instruction": "pop rdi"
      },
      {
        "addr": "14298aebe",
        "instruction": "pop rsi"
      },
      {
        "addr": "14298aebf",
        "instruction": "pop r14"
      },
      {
        "addr": "14298aec1",
        "instruction": "pop rbp"
      },
      {
        "addr": "14298aec2",
        "instruction": "jmp sub_14298AF20",
        "refs": [
          {
            "addr": "0x14298af20",
            "name": "sub_14298AF20"
          }
        ]
      },
      {
        "addr": "14298aec7",
        "instruction": "mov [rsp+100h+Reserved], 0; Reserved",
        "label": "loc_14298AEC7",
        "comments": [
          "Reserved"
        ]
      },
      {
        "addr": "14298aed0",
        "instruction": "xor ecx, ecx; Expression",
        "comments": [
          "Expression"
        ]
      },
      {
        "addr": "14298aed2",
        "instruction": "xor edx, edx; FunctionName",
        "comments": [
          "FunctionName"
        ]
      },
      {
        "addr": "14298aed4",
        "instruction": "xor r8d, r8d; FileName",
        "comments": [
          "FileName"
        ]
      },
      {
        "addr": "14298aed7",
        "instruction": "xor r9d, r9d; LineNo",
        "comments": [
          "LineNo"
        ]
      },
      {
        "addr": "14298aeda",
        "instruction": "call cs:_invoke_watson",
        "refs": [
          {
            "addr": "0x150cce8d0",
            "name": "_invoke_watson"
          }
        ]
      },
      {
        "addr": "14298aef0",
        "instruction": "mov [rsp-8+arg_8], rdx",
        "label": "loc_14298AEF0"
      },
      {
        "addr": "14298aef5",
        "instruction": "push rbp"
      },
      {
        "addr": "14298aef6",
        "instruction": "push r14"
      },
      {
        "addr": "14298aef8",
        "instruction": "push rsi"
      },
      {
        "addr": "14298aef9",
        "instruction": "push rdi"
      },
      {
        "addr": "14298aefa",
        "instruction": "push rbx"
      },
      {
        "addr": "14298aefb",
        "instruction": "sub rsp, 30h"
      },
      {
        "addr": "14298aeff",
        "instruction": "lea rbp, [rdx+80h]"
      },
      {
        "addr": "14298af06",
        "instruction": "lea rcx, [rbp+80h+var_78]"
      },
      {
        "addr": "14298af0a",
        "instruction": "call sub_1400A2BE0",
        "refs": [
          {
            "addr": "0x1400a2be0",
            "name": "sub_1400A2BE0"
          }
        ]
      },
      {
        "addr": "14298af0f",
        "instruction": "nop"
      },
      {
        "addr": "14298af10",
        "instruction": "add rsp, 30h"
      },
      {
        "addr": "14298af14",
        "instruction": "pop rbx"
      },
      {
        "addr": "14298af15",
        "instruction": "pop rdi"
      },
      {
        "addr": "14298af16",
        "instruction": "pop rsi"
      },
      {
        "addr": "14298af17",
        "instruction": "pop r14"
      },
      {
        "addr": "14298af19",
        "instruction": "pop rbp"
      },
      {
        "addr": "14298af1a",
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
        "name": "var_D8",
        "offset": "0x28",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_C8",
        "offset": "0x38",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_B8",
        "offset": "0x48",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_A8",
        "offset": "0x58",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_98",
        "offset": "0x68",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_88",
        "offset": "0x78",
        "size": "0x4",
        "type": "_DWORD"
      },
      {
        "name": "var_78",
        "offset": "0x88",
        "size": "0x4",
        "type": "_DWORD"
      },
      {
        "name": "var_70",
        "offset": "0x90",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_58",
        "offset": "0xa8",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_50",
        "offset": "0xb0",
        "size": "0x4",
        "type": "_DWORD"
      },
      {
        "name": "var_4C",
        "offset": "0xb4",
        "size": "0x4",
        "type": "_DWORD"
      },
      {
        "name": "var_48",
        "offset": "0xb8",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_40",
        "offset": "0xc0",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_38",
        "offset": "0xc8",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_30",
        "offset": "0xd0",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_28",
        "offset": "0xd8",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "__saved_registers",
        "offset": "0x100",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "__return_address",
        "offset": "0x108",
        "size": "0x8",
        "type": "_UNKNOWN *"
      },
      {
        "name": "arg_8",
        "offset": "0x118",
        "size": "0x8",
        "type": "_QWORD"
      }
    ],
    "return_type": "__int64",
    "arguments": [
      {
        "name": "arg0",
        "type": "__int64"
      }
    ]
  },
  "instruction_count": 153,
  "total_instructions": 153,
  "cursor": {
    "done": true
  }
}
```
