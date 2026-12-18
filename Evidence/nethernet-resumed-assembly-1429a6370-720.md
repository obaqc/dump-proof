# LAN dispatcher assembly 0x1429A6370 offset 720

Windows Client 26.70.i64; AMD64; IDA session 5a58d8ce; 2026-12-18.

```json
{
  "addr": "0x1429a6370",
  "asm": {
    "name": "sub_1429A6370",
    "start_ea": "0x1429a6370",
    "segment": ".text",
    "lines": [
      {
        "addr": "1429a7112",
        "instruction": "mov [rdx], r9",
        "label": "loc_1429A7112"
      },
      {
        "addr": "1429a7115",
        "instruction": "mov rdx, [rcx+8]",
        "label": "loc_1429A7115"
      },
      {
        "addr": "1429a7119",
        "instruction": "mov [r9+8], rdx"
      },
      {
        "addr": "1429a711d",
        "instruction": "movzx edx, byte ptr [r9+18h]"
      },
      {
        "addr": "1429a7122",
        "instruction": "movzx r10d, byte ptr [rcx+18h]"
      },
      {
        "addr": "1429a7127",
        "instruction": "mov [r9+18h], r10b"
      },
      {
        "addr": "1429a712b",
        "instruction": "mov [rcx+18h], dl"
      },
      {
        "addr": "1429a712e",
        "instruction": "lea r11, [rsi+328h]"
      },
      {
        "addr": "1429a7135",
        "instruction": "cmp byte ptr [rcx+18h], 1"
      },
      {
        "addr": "1429a7139",
        "instruction": "jz short loc_1429A7149",
        "refs": [
          {
            "addr": "0x1429a7149",
            "name": "loc_1429A7149"
          }
        ]
      },
      {
        "addr": "1429a713b",
        "instruction": "jmp loc_1429A7405",
        "refs": [
          {
            "addr": "0x1429a7405",
            "name": "loc_1429A7405"
          }
        ]
      },
      {
        "addr": "1429a7140",
        "instruction": "mov byte ptr [r8+18h], 0",
        "label": "loc_1429A7140"
      },
      {
        "addr": "1429a7145",
        "instruction": "mov r8, [rax+8]",
        "label": "loc_1429A7145"
      },
      {
        "addr": "1429a7149",
        "instruction": "mov rdx, [r11]",
        "label": "loc_1429A7149"
      },
      {
        "addr": "1429a714c",
        "instruction": "cmp rax, [rdx+8]"
      },
      {
        "addr": "1429a7150",
        "instruction": "jz loc_1429A7401",
        "refs": [
          {
            "addr": "0x1429a7401",
            "name": "loc_1429A7401"
          }
        ]
      },
      {
        "addr": "1429a7156",
        "instruction": "mov rdx, rax"
      },
      {
        "addr": "1429a7159",
        "instruction": "cmp byte ptr [rax+18h], 1"
      },
      {
        "addr": "1429a715d",
        "instruction": "jnz loc_1429A73FE",
        "refs": [
          {
            "addr": "0x1429a73fe",
            "name": "loc_1429A73FE"
          }
        ]
      },
      {
        "addr": "1429a7163",
        "instruction": "mov rax, r8"
      },
      {
        "addr": "1429a7166",
        "instruction": "mov r8, [r8]"
      },
      {
        "addr": "1429a7169",
        "instruction": "cmp rdx, r8"
      },
      {
        "addr": "1429a716c",
        "instruction": "jz short loc_1429A71B3",
        "refs": [
          {
            "addr": "0x1429a71b3",
            "name": "loc_1429A71B3"
          }
        ]
      },
      {
        "addr": "1429a716e",
        "instruction": "cmp byte ptr [r8+18h], 0"
      },
      {
        "addr": "1429a7173",
        "instruction": "jnz loc_1429A7212",
        "refs": [
          {
            "addr": "0x1429a7212",
            "name": "loc_1429A7212"
          }
        ]
      },
      {
        "addr": "1429a7179",
        "instruction": "mov byte ptr [r8+18h], 1"
      },
      {
        "addr": "1429a717e",
        "instruction": "mov byte ptr [rax+18h], 0"
      },
      {
        "addr": "1429a7182",
        "instruction": "mov r8, [rax]"
      },
      {
        "addr": "1429a7185",
        "instruction": "mov r9, [r8+10h]"
      },
      {
        "addr": "1429a7189",
        "instruction": "mov [rax], r9"
      },
      {
        "addr": "1429a718c",
        "instruction": "cmp byte ptr [r9+19h], 0"
      },
      {
        "addr": "1429a7191",
        "instruction": "jnz short loc_1429A7197",
        "refs": [
          {
            "addr": "0x1429a7197",
            "name": "loc_1429A7197"
          }
        ]
      },
      {
        "addr": "1429a7193",
        "instruction": "mov [r9+8], rax"
      },
      {
        "addr": "1429a7197",
        "instruction": "mov r9, [rax+8]",
        "label": "loc_1429A7197"
      },
      {
        "addr": "1429a719b",
        "instruction": "mov [r8+8], r9"
      },
      {
        "addr": "1429a719f",
        "instruction": "mov r10, [r11]"
      },
      {
        "addr": "1429a71a2",
        "instruction": "cmp rax, [r10+8]"
      },
      {
        "addr": "1429a71a6",
        "instruction": "jz short loc_1429A71FD",
        "refs": [
          {
            "addr": "0x1429a71fd",
            "name": "loc_1429A71FD"
          }
        ]
      },
      {
        "addr": "1429a71a8",
        "instruction": "cmp rax, [r9+10h]"
      },
      {
        "addr": "1429a71ac",
        "instruction": "jz short loc_1429A7203",
        "refs": [
          {
            "addr": "0x1429a7203",
            "name": "loc_1429A7203"
          }
        ]
      },
      {
        "addr": "1429a71ae",
        "instruction": "mov [r9], r8"
      },
      {
        "addr": "1429a71b1",
        "instruction": "jmp short loc_1429A7207",
        "refs": [
          {
            "addr": "0x1429a7207",
            "name": "loc_1429A7207"
          }
        ]
      },
      {
        "addr": "1429a71b3",
        "instruction": "mov r8, [rax+10h]",
        "label": "loc_1429A71B3"
      },
      {
        "addr": "1429a71b7",
        "instruction": "cmp byte ptr [r8+18h], 0"
      },
      {
        "addr": "1429a71bc",
        "instruction": "jnz loc_1429A7253",
        "refs": [
          {
            "addr": "0x1429a7253",
            "name": "loc_1429A7253"
          }
        ]
      },
      {
        "addr": "1429a71c2",
        "instruction": "mov byte ptr [r8+18h], 1"
      },
      {
        "addr": "1429a71c7",
        "instruction": "mov byte ptr [rax+18h], 0"
      },
      {
        "addr": "1429a71cb",
        "instruction": "mov r8, [rax+10h]"
      },
      {
        "addr": "1429a71cf",
        "instruction": "mov r9, [r8]"
      },
      {
        "addr": "1429a71d2",
        "instruction": "mov [rax+10h], r9"
      },
      {
        "addr": "1429a71d6",
        "instruction": "cmp byte ptr [r9+19h], 0"
      },
      {
        "addr": "1429a71db",
        "instruction": "jnz short loc_1429A71E1",
        "refs": [
          {
            "addr": "0x1429a71e1",
            "name": "loc_1429A71E1"
          }
        ]
      },
      {
        "addr": "1429a71dd",
        "instruction": "mov [r9+8], rax"
      },
      {
        "addr": "1429a71e1",
        "instruction": "mov r9, [rax+8]",
        "label": "loc_1429A71E1"
      },
      {
        "addr": "1429a71e5",
        "instruction": "mov [r8+8], r9"
      },
      {
        "addr": "1429a71e9",
        "instruction": "mov r10, [r11]"
      },
      {
        "addr": "1429a71ec",
        "instruction": "cmp rax, [r10+8]"
      },
      {
        "addr": "1429a71f0",
        "instruction": "jz short loc_1429A723F",
        "refs": [
          {
            "addr": "0x1429a723f",
            "name": "loc_1429A723F"
          }
        ]
      },
      {
        "addr": "1429a71f2",
        "instruction": "cmp rax, [r9]"
      },
      {
        "addr": "1429a71f5",
        "instruction": "jz short loc_1429A7245",
        "refs": [
          {
            "addr": "0x1429a7245",
            "name": "loc_1429A7245"
          }
        ]
      },
      {
        "addr": "1429a71f7",
        "instruction": "mov [r9+10h], r8"
      },
      {
        "addr": "1429a71fb",
        "instruction": "jmp short loc_1429A7248",
        "refs": [
          {
            "addr": "0x1429a7248",
            "name": "loc_1429A7248"
          }
        ]
      },
      {
        "addr": "1429a71fd",
        "instruction": "mov [r10+8], r8",
        "label": "loc_1429A71FD"
      },
      {
        "addr": "1429a7201",
        "instruction": "jmp short loc_1429A7207",
        "refs": [
          {
            "addr": "0x1429a7207",
            "name": "loc_1429A7207"
          }
        ]
      },
      {
        "addr": "1429a7203",
        "instruction": "mov [r9+10h], r8",
        "label": "loc_1429A7203"
      },
      {
        "addr": "1429a7207",
        "instruction": "mov [r8+10h], rax",
        "label": "loc_1429A7207"
      },
      {
        "addr": "1429a720b",
        "instruction": "mov [rax+8], r8"
      },
      {
        "addr": "1429a720f",
        "instruction": "mov r8, [rax]"
      },
      {
        "addr": "1429a7212",
        "instruction": "cmp byte ptr [r8+19h], 0",
        "label": "loc_1429A7212"
      },
      {
        "addr": "1429a7217",
        "instruction": "jnz loc_1429A7145",
        "refs": [
          {
            "addr": "0x1429a7145",
            "name": "loc_1429A7145"
          }
        ]
      },
      {
        "addr": "1429a721d",
        "instruction": "mov r10, [r8]"
      },
      {
        "addr": "1429a7220",
        "instruction": "mov r9, [r8+10h]"
      },
      {
        "addr": "1429a7224",
        "instruction": "cmp byte ptr [r9+18h], 1"
      },
      {
        "addr": "1429a7229",
        "instruction": "movzx r10d, byte ptr [r10+18h]"
      },
      {
        "addr": "1429a722e",
        "instruction": "jnz short loc_1429A7280",
        "refs": [
          {
            "addr": "0x1429a7280",
            "name": "loc_1429A7280"
          }
        ]
      },
      {
        "addr": "1429a7230",
        "instruction": "cmp r10b, 1"
      },
      {
        "addr": "1429a7234",
        "instruction": "jz loc_1429A7140",
        "refs": [
          {
            "addr": "0x1429a7140",
            "name": "loc_1429A7140"
          }
        ]
      },
      {
        "addr": "1429a723a",
        "instruction": "jmp loc_1429A732C",
        "refs": [
          {
            "addr": "0x1429a732c",
            "name": "loc_1429A732C"
          }
        ]
      },
      {
        "addr": "1429a723f",
        "instruction": "mov [r10+8], r8",
        "label": "loc_1429A723F"
      },
      {
        "addr": "1429a7243",
        "instruction": "jmp short loc_1429A7248",
        "refs": [
          {
            "addr": "0x1429a7248",
            "name": "loc_1429A7248"
          }
        ]
      },
      {
        "addr": "1429a7245",
        "instruction": "mov [r9], r8",
        "label": "loc_1429A7245"
      },
      {
        "addr": "1429a7248",
        "instruction": "mov [r8], rax",
        "label": "loc_1429A7248"
      },
      {
        "addr": "1429a724b",
        "instruction": "mov [rax+8], r8"
      },
      {
        "addr": "1429a724f",
        "instruction": "mov r8, [rax+10h]"
      },
      {
        "addr": "1429a7253",
        "instruction": "cmp byte ptr [r8+19h], 0",
        "label": "loc_1429A7253"
      },
      {
        "addr": "1429a7258",
        "instruction": "jnz loc_1429A7145",
        "refs": [
          {
            "addr": "0x1429a7145",
            "name": "loc_1429A7145"
          }
        ]
      },
      {
        "addr": "1429a725e",
        "instruction": "mov r9, [r8]"
      },
      {
        "addr": "1429a7261",
        "instruction": "mov r10, [r8+10h]"
      },
      {
        "addr": "1429a7265",
        "instruction": "cmp byte ptr [r9+18h], 1"
      },
      {
        "addr": "1429a726a",
        "instruction": "movzx r10d, byte ptr [r10+18h]"
      },
      {
        "addr": "1429a726f",
        "instruction": "jnz short loc_1429A72CD",
        "refs": [
          {
            "addr": "0x1429a72cd",
            "name": "loc_1429A72CD"
          }
        ]
      },
      {
        "addr": "1429a7271",
        "instruction": "cmp r10b, 1"
      },
      {
        "addr": "1429a7275",
        "instruction": "jz loc_1429A7140",
        "refs": [
          {
            "addr": "0x1429a7140",
            "name": "loc_1429A7140"
          }
        ]
      },
      {
        "addr": "1429a727b",
        "instruction": "jmp loc_1429A739F",
        "refs": [
          {
            "addr": "0x1429a739f",
            "name": "loc_1429A739F"
          }
        ]
      },
      {
        "addr": "1429a7280",
        "instruction": "cmp r10b, 1",
        "label": "loc_1429A7280"
      },
      {
        "addr": "1429a7284",
        "instruction": "jnz loc_1429A732C",
        "refs": [
          {
            "addr": "0x1429a732c",
            "name": "loc_1429A732C"
          }
        ]
      },
      {
        "addr": "1429a728a",
        "instruction": "mov byte ptr [r9+18h], 1"
      },
      {
        "addr": "1429a728f",
        "instruction": "mov byte ptr [r8+18h], 0"
      },
      {
        "addr": "1429a7294",
        "instruction": "mov r9, [r8+10h]"
      },
      {
        "addr": "1429a7298",
        "instruction": "mov r10, [r9]"
      },
      {
        "addr": "1429a729b",
        "instruction": "mov [r8+10h], r10"
      },
      {
        "addr": "1429a729f",
        "instruction": "cmp byte ptr [r10+19h], 0"
      },
      {
        "addr": "1429a72a4",
        "instruction": "jnz short loc_1429A72AA",
        "refs": [
          {
            "addr": "0x1429a72aa",
            "name": "loc_1429A72AA"
          }
        ]
      },
      {
        "addr": "1429a72a6",
        "instruction": "mov [r10+8], r8"
      },
      {
        "addr": "1429a72aa",
        "instruction": "mov r10, [r8+8]",
        "label": "loc_1429A72AA"
      },
      {
        "addr": "1429a72ae",
        "instruction": "mov [r9+8], r10"
      },
      {
        "addr": "1429a72b2",
        "instruction": "lea r11, [rsi+328h]"
      },
      {
        "addr": "1429a72b9",
        "instruction": "mov r11, [r11]"
      },
      {
        "addr": "1429a72bc",
        "instruction": "cmp r8, [r11+8]"
      },
      {
        "addr": "1429a72c0",
        "instruction": "jz short loc_1429A7319",
        "refs": [
          {
            "addr": "0x1429a7319",
            "name": "loc_1429A7319"
          }
        ]
      },
      {
        "addr": "1429a72c2",
        "instruction": "cmp r8, [r10]"
      },
      {
        "addr": "1429a72c5",
        "instruction": "jz short loc_1429A731F",
        "refs": [
          {
            "addr": "0x1429a731f",
            "name": "loc_1429A731F"
          }
        ]
      },
      {
        "addr": "1429a72c7",
        "instruction": "mov [r10+10h], r9"
      },
      {
        "addr": "1429a72cb",
        "instruction": "jmp short loc_1429A7322",
        "refs": [
          {
            "addr": "0x1429a7322",
            "name": "loc_1429A7322"
          }
        ]
      },
      {
        "addr": "1429a72cd",
        "instruction": "cmp r10b, 1",
        "label": "loc_1429A72CD"
      },
      {
        "addr": "1429a72d1",
        "instruction": "jnz loc_1429A739F",
        "refs": [
          {
            "addr": "0x1429a739f",
            "name": "loc_1429A739F"
          }
        ]
      },
      {
        "addr": "1429a72d7",
        "instruction": "mov byte ptr [r9+18h], 1"
      },
      {
        "addr": "1429a72dc",
        "instruction": "mov byte ptr [r8+18h], 0"
      },
      {
        "addr": "1429a72e1",
        "instruction": "mov r9, [r8]"
      },
      {
        "addr": "1429a72e4",
        "instruction": "mov r10, [r9+10h]"
      },
      {
        "addr": "1429a72e8",
        "instruction": "mov [r8], r10"
      },
      {
        "addr": "1429a72eb",
        "instruction": "cmp byte ptr [r10+19h], 0"
      },
      {
        "addr": "1429a72f0",
        "instruction": "jnz short loc_1429A72F6",
        "refs": [
          {
            "addr": "0x1429a72f6",
            "name": "loc_1429A72F6"
          }
        ]
      },
      {
        "addr": "1429a72f2",
        "instruction": "mov [r10+8], r8"
      },
      {
        "addr": "1429a72f6",
        "instruction": "mov r10, [r8+8]",
        "label": "loc_1429A72F6"
      },
      {
        "addr": "1429a72fa",
        "instruction": "mov [r9+8], r10"
      },
      {
        "addr": "1429a72fe",
        "instruction": "lea r11, [rsi+328h]"
      },
      {
        "addr": "1429a7305",
        "instruction": "mov r11, [r11]"
      },
      {
        "addr": "1429a7308",
        "instruction": "cmp r8, [r11+8]"
      },
      {
        "addr": "1429a730c",
        "instruction": "jz short loc_1429A7389",
        "refs": [
          {
            "addr": "0x1429a7389",
            "name": "loc_1429A7389"
          }
        ]
      },
      {
        "addr": "1429a730e",
        "instruction": "cmp r8, [r10+10h]"
      },
      {
        "addr": "1429a7312",
        "instruction": "jz short loc_1429A738F",
        "refs": [
          {
            "addr": "0x1429a738f",
            "name": "loc_1429A738F"
          }
        ]
      },
      {
        "addr": "1429a7314",
        "instruction": "mov [r10], r9"
      },
      {
        "addr": "1429a7317",
        "instruction": "jmp short loc_1429A7393",
        "refs": [
          {
            "addr": "0x1429a7393",
            "name": "loc_1429A7393"
          }
        ]
      },
      {
        "addr": "1429a7319",
        "instruction": "mov [r11+8], r9",
        "label": "loc_1429A7319"
      },
      {
        "addr": "1429a731d",
        "instruction": "jmp short loc_1429A7322",
        "refs": [
          {
            "addr": "0x1429a7322",
            "name": "loc_1429A7322"
          }
        ]
      },
      {
        "addr": "1429a731f",
        "instruction": "mov [r10], r9",
        "label": "loc_1429A731F"
      },
      {
        "addr": "1429a7322",
        "instruction": "mov [r9], r8",
        "label": "loc_1429A7322"
      },
      {
        "addr": "1429a7325",
        "instruction": "mov [r8+8], r9"
      },
      {
        "addr": "1429a7329",
        "instruction": "mov r8, [rax]"
      },
      {
        "addr": "1429a732c",
        "instruction": "movzx r9d, byte ptr [rax+18h]",
        "label": "loc_1429A732C"
      },
      {
        "addr": "1429a7331",
        "instruction": "mov [r8+18h], r9b"
      },
      {
        "addr": "1429a7335",
        "instruction": "mov byte ptr [rax+18h], 1"
      },
      {
        "addr": "1429a7339",
        "instruction": "mov r8, [r8]"
      },
      {
        "addr": "1429a733c",
        "instruction": "mov byte ptr [r8+18h], 1"
      },
      {
        "addr": "1429a7341",
        "instruction": "mov r8, [rax]"
      },
      {
        "addr": "1429a7344",
        "instruction": "mov r9, [r8+10h]"
      },
      {
        "addr": "1429a7348",
        "instruction": "mov [rax], r9"
      },
      {
        "addr": "1429a734b",
        "instruction": "cmp byte ptr [r9+19h], 0"
      },
      {
        "addr": "1429a7350",
        "instruction": "jnz short loc_1429A7356",
        "refs": [
          {
            "addr": "0x1429a7356",
            "name": "loc_1429A7356"
          }
        ]
      },
      {
        "addr": "1429a7352",
        "instruction": "mov [r9+8], rax"
      },
      {
        "addr": "1429a7356",
        "instruction": "mov r9, [rax+8]",
        "label": "loc_1429A7356"
      },
      {
        "addr": "1429a735a",
        "instruction": "mov [r8+8], r9"
      },
      {
        "addr": "1429a735e",
        "instruction": "lea r10, [rsi+328h]"
      },
      {
        "addr": "1429a7365",
        "instruction": "mov r10, [r10]"
      },
      {
        "addr": "1429a7368",
        "instruction": "cmp rax, [r10+8]"
      },
      {
        "addr": "1429a736c",
        "instruction": "jz short loc_1429A7379",
        "refs": [
          {
            "addr": "0x1429a7379",
            "name": "loc_1429A7379"
          }
        ]
      },
      {
        "addr": "1429a736e",
        "instruction": "cmp rax, [r9+10h]"
      },
      {
        "addr": "1429a7372",
        "instruction": "jz short loc_1429A737F",
        "refs": [
          {
            "addr": "0x1429a737f",
            "name": "loc_1429A737F"
          }
        ]
      },
      {
        "addr": "1429a7374",
        "instruction": "mov [r9], r8"
      },
      {
        "addr": "1429a7377",
        "instruction": "jmp short loc_1429A7383",
        "refs": [
          {
            "addr": "0x1429a7383",
            "name": "loc_1429A7383"
          }
        ]
      },
      {
        "addr": "1429a7379",
        "instruction": "mov [r10+8], r8",
        "label": "loc_1429A7379"
      },
      {
        "addr": "1429a737d",
        "instruction": "jmp short loc_1429A7383",
        "refs": [
          {
            "addr": "0x1429a7383",
            "name": "loc_1429A7383"
          }
        ]
      },
      {
        "addr": "1429a737f",
        "instruction": "mov [r9+10h], r8",
        "label": "loc_1429A737F"
      },
      {
        "addr": "1429a7383",
        "instruction": "mov [r8+10h], rax",
        "label": "loc_1429A7383"
      },
      {
        "addr": "1429a7387",
        "instruction": "jmp short loc_1429A73FA",
        "refs": [
          {
            "addr": "0x1429a73fa",
            "name": "loc_1429A73FA"
          }
        ]
      },
      {
        "addr": "1429a7389",
        "instruction": "mov [r11+8], r9",
        "label": "loc_1429A7389"
      },
      {
        "addr": "1429a738d",
        "instruction": "jmp short loc_1429A7393",
        "refs": [
          {
            "addr": "0x1429a7393",
            "name": "loc_1429A7393"
          }
        ]
      },
      {
        "addr": "1429a738f",
        "instruction": "mov [r10+10h], r9",
        "label": "loc_1429A738F"
      },
      {
        "addr": "1429a7393",
        "instruction": "mov [r9+10h], r8",
        "label": "loc_1429A7393"
      },
      {
        "addr": "1429a7397",
        "instruction": "mov [r8+8], r9"
      },
      {
        "addr": "1429a739b",
        "instruction": "mov r8, [rax+10h]"
      },
      {
        "addr": "1429a739f",
        "instruction": "movzx r9d, byte ptr [rax+18h]",
        "label": "loc_1429A739F"
      },
      {
        "addr": "1429a73a4",
        "instruction": "mov [r8+18h], r9b"
      },
      {
        "addr": "1429a73a8",
        "instruction": "mov byte ptr [rax+18h], 1"
      },
      {
        "addr": "1429a73ac",
        "instruction": "mov r8, [r8+10h]"
      },
      {
        "addr": "1429a73b0",
        "instruction": "mov byte ptr [r8+18h], 1"
      },
      {
        "addr": "1429a73b5",
        "instruction": "mov r8, [rax+10h]"
      },
      {
        "addr": "1429a73b9",
        "instruction": "mov r9, [r8]"
      },
      {
        "addr": "1429a73bc",
        "instruction": "mov [rax+10h], r9"
      },
      {
        "addr": "1429a73c0",
        "instruction": "cmp byte ptr [r9+19h], 0"
      },
      {
        "addr": "1429a73c5",
        "instruction": "jnz short loc_1429A73CB",
        "refs": [
          {
            "addr": "0x1429a73cb",
            "name": "loc_1429A73CB"
          }
        ]
      },
      {
        "addr": "1429a73c7",
        "instruction": "mov [r9+8], rax"
      },
      {
        "addr": "1429a73cb",
        "instruction": "mov r9, [rax+8]",
        "label": "loc_1429A73CB"
      },
      {
        "addr": "1429a73cf",
        "instruction": "mov [r8+8], r9"
      },
      {
        "addr": "1429a73d3",
        "instruction": "lea r10, [rsi+328h]"
      },
      {
        "addr": "1429a73da",
        "instruction": "mov r10, [r10]"
      },
      {
        "addr": "1429a73dd",
        "instruction": "cmp rax, [r10+8]"
      },
      {
        "addr": "1429a73e1",
        "instruction": "jz short loc_1429A73EE",
        "refs": [
          {
            "addr": "0x1429a73ee",
            "name": "loc_1429A73EE"
          }
        ]
      },
      {
        "addr": "1429a73e3",
        "instruction": "cmp rax, [r9]"
      },
      {
        "addr": "1429a73e6",
        "instruction": "jz short loc_1429A73F4",
        "refs": [
          {
            "addr": "0x1429a73f4",
            "name": "loc_1429A73F4"
          }
        ]
      },
      {
        "addr": "1429a73e8",
        "instruction": "mov [r9+10h], r8"
      },
      {
        "addr": "1429a73ec",
        "instruction": "jmp short loc_1429A73F7",
        "refs": [
          {
            "addr": "0x1429a73f7",
            "name": "loc_1429A73F7"
          }
        ]
      },
      {
        "addr": "1429a73ee",
        "instruction": "mov [r10+8], r8",
        "label": "loc_1429A73EE"
      },
      {
        "addr": "1429a73f2",
        "instruction": "jmp short loc_1429A73F7",
        "refs": [
          {
            "addr": "0x1429a73f7",
            "name": "loc_1429A73F7"
          }
        ]
      },
      {
        "addr": "1429a73f4",
        "instruction": "mov [r9], r8",
        "label": "loc_1429A73F4"
      },
      {
        "addr": "1429a73f7",
        "instruction": "mov [r8], rax",
        "label": "loc_1429A73F7"
      },
      {
        "addr": "1429a73fa",
        "instruction": "mov [rax+8], r8",
        "label": "loc_1429A73FA"
      },
      {
        "addr": "1429a73fe",
        "instruction": "mov rax, rdx",
        "label": "loc_1429A73FE"
      },
      {
        "addr": "1429a7401",
        "instruction": "mov byte ptr [rax+18h], 1",
        "label": "loc_1429A7401"
      },
      {
        "addr": "1429a7405",
        "instruction": "mov rax, [rsi+330h]",
        "label": "loc_1429A7405"
      },
      {
        "addr": "1429a740c",
        "instruction": "test rax, rax"
      },
      {
        "addr": "1429a740f",
        "instruction": "jz loc_1429A6F15",
        "refs": [
          {
            "addr": "0x1429a6f15",
            "name": "loc_1429A6F15"
          }
        ]
      },
      {
        "addr": "1429a7415",
        "instruction": "dec rax"
      },
      {
        "addr": "1429a7418",
        "instruction": "mov [rsi+330h], rax"
      },
      {
        "addr": "1429a741f",
        "instruction": "jmp loc_1429A6F15",
        "refs": [
          {
            "addr": "0x1429a6f15",
            "name": "loc_1429A6F15"
          }
        ]
      },
      {
        "addr": "1429a7424",
        "instruction": "mov [rbp+2C0h+var_170], 0",
        "label": "loc_1429A7424"
      },
      {
        "addr": "1429a742b",
        "instruction": "mov [rbp+2C0h+var_100], 0"
      },
      {
        "addr": "1429a7432",
        "instruction": "lea rax, aRejectingInval; \"rejecting invalid wrapped message\"",
        "refs": [
          {
            "addr": "0x1508de9eb",
            "name": "aRejectingInval",
            "string": "rejecting invalid wrapped message"
          }
        ]
      },
      {
        "addr": "1429a7439",
        "instruction": "mov qword ptr [rbp+2C0h+var_F8], rax"
      },
      {
        "addr": "1429a7440",
        "instruction": "mov qword ptr [rbp+2C0h+var_F8+8], 21h ; '!'"
      },
      {
        "addr": "1429a744b",
        "instruction": "mov ecx, 21h ; '!'"
      },
      {
        "addr": "1429a7450",
        "instruction": "jmp loc_1429A780D",
        "refs": [
          {
            "addr": "0x1429a780d",
            "name": "loc_1429A780D"
          }
        ]
      },
      {
        "addr": "1429a7455",
        "instruction": "mov eax, [rdi+28h]",
        "label": "loc_1429A7455"
      },
      {
        "addr": "1429a7458",
        "instruction": "mov bl, 1"
      },
      {
        "addr": "1429a745a",
        "instruction": "cmp eax, [r15+0C0h]"
      },
      {
        "addr": "1429a7461",
        "instruction": "jnz short loc_1429A746C",
        "refs": [
          {
            "addr": "0x1429a746c",
            "name": "loc_1429A746C"
          }
        ]
      },
      {
        "addr": "1429a7463",
        "instruction": "mov rcx, [rbp+2C0h+var_68]"
      },
      {
        "addr": "1429a746a",
        "instruction": "jmp short loc_1429A74E7",
        "refs": [
          {
            "addr": "0x1429a74e7",
            "name": "loc_1429A74E7"
          }
        ]
      },
      {
        "addr": "1429a746c",
        "instruction": "mov rcx, rdi",
        "label": "loc_1429A746C"
      },
      {
        "addr": "1429a746f",
        "instruction": "call sub_14006F630",
        "refs": [
          {
            "addr": "0x14006f630",
            "name": "sub_14006F630"
          }
        ]
      },
      {
        "addr": "1429a7474",
        "instruction": "mov word ptr [rbp+2C0h+var_60], ax"
      },
      {
        "addr": "1429a747b",
        "instruction": "lea rcx, [r15+98h]"
      },
      {
        "addr": "1429a7482",
        "instruction": "call sub_14006F630",
        "refs": [
          {
            "addr": "0x14006f630",
            "name": "sub_14006F630"
          }
        ]
      },
      {
        "addr": "1429a7487",
        "instruction": "cmp word ptr [rbp+2C0h+var_60], ax"
      },
      {
        "addr": "1429a748e",
        "instruction": "mov rcx, [rbp+2C0h+var_68]"
      },
      {
        "addr": "1429a7495",
        "instruction": "jnz short loc_1429A74E7",
        "refs": [
          {
            "addr": "0x1429a74e7",
            "name": "loc_1429A74E7"
          }
        ]
      },
      {
        "addr": "1429a7497",
        "instruction": "mov rcx, rdi"
      },
      {
        "addr": "1429a749a",
        "instruction": "call sub_14006F620",
        "refs": [
          {
            "addr": "0x14006f620",
            "name": "sub_14006F620"
          }
        ]
      },
      {
        "addr": "1429a749f",
        "instruction": "lea rbx, [rbp+2C0h+var_E0]"
      },
      {
        "addr": "1429a74a6",
        "instruction": "mov rcx, rax"
      },
      {
        "addr": "1429a74a9",
        "instruction": "mov rdx, rbx"
      },
      {
        "addr": "1429a74ac",
        "instruction": "call sub_1400738D0",
        "refs": [
          {
            "addr": "0x1400738d0",
            "name": "sub_1400738D0"
          }
        ]
      },
      {
        "addr": "1429a74b1",
        "instruction": "lea rcx, [r15+98h]"
      },
      {
        "addr": "1429a74b8",
        "instruction": "call sub_14006F620",
        "refs": [
          {
            "addr": "0x14006f620",
            "name": "sub_14006F620"
          }
        ]
      },
      {
        "addr": "1429a74bd",
        "instruction": "lea rdx, [rbp+2C0h+var_218]"
      },
      {
        "addr": "1429a74c4",
        "instruction": "mov rcx, rax"
      },
      {
        "addr": "1429a74c7",
        "instruction": "call sub_1400738D0",
        "refs": [
          {
            "addr": "0x1400738d0",
            "name": "sub_1400738D0"
          }
        ]
      },
      {
        "addr": "1429a74cc",
        "instruction": "mov rcx, rbx"
      },
      {
        "addr": "1429a74cf",
        "instruction": "lea rdx, [rbp+2C0h+var_218]"
      }
    ],
    "stack_frame": [
      {
        "name": "var_320",
        "offset": "0x78",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_318",
        "offset": "0x80",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_308",
        "offset": "0x90",
        "size": "0x1",
        "type": "_BYTE"
      },
      {
        "name": "var_2E8",
        "offset": "0xb0",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_2D8",
        "offset": "0xc0",
        "size": "0x1",
        "type": "_BYTE"
      },
      {
        "name": "var_2D0",
        "offset": "0xc8",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_2C0",
        "offset": "0xd8",
        "size": "0x1",
        "type": "_BYTE"
      },
      {
        "name": "var_2B8",
        "offset": "0xe0",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_2A8",
        "offset": "0xf0",
        "size": "0x1",
        "type": "_BYTE"
      },
      {
        "name": "var_2A0",
        "offset": "0xf8",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_290",
        "offset": "0x108",
        "size": "0x1",
        "type": "_BYTE"
      },
      {
        "name": "var_288",
        "offset": "0x110",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_280",
        "offset": "0x118",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_278",
        "offset": "0x120",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_270",
        "offset": "0x128",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_260",
        "offset": "0x138",
        "size": "0x1c",
        "type": "_BYTE[28]"
      },
      {
        "name": "var_240",
        "offset": "0x158",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_230",
        "offset": "0x168",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_220",
        "offset": "0x178",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_218",
        "offset": "0x180",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_210",
        "offset": "0x188",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_208",
        "offset": "0x190",
        "size": "0x1",
        "type": "_BYTE"
      },
      {
        "name": "var_200",
        "offset": "0x198",
        "size": "0x1",
        "type": "_BYTE"
      },
      {
        "name": "var_1F8",
        "offset": "0x1a0",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_1E8",
        "offset": "0x1b0",
        "size": "0x1",
        "type": "_BYTE"
      },
      {
        "name": "var_1E0",
        "offset": "0x1b8",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_1D0",
        "offset": "0x1c8",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_1C0",
        "offset": "0x1d8",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_1B0",
        "offset": "0x1e8",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_1A0",
        "offset": "0x1f8",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_190",
        "offset": "0x208",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_180",
        "offset": "0x218",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_178",
        "offset": "0x220",
        "size": "0x1",
        "type": "_BYTE"
      },
      {
        "name": "var_170",
        "offset": "0x228",
        "size": "0x1",
        "type": "_BYTE"
      },
      {
        "name": "var_168",
        "offset": "0x230",
        "size": "0x1",
        "type": "_BYTE"
      },
      {
        "name": "var_138",
        "offset": "0x260",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_128",
        "offset": "0x270",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_118",
        "offset": "0x280",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_108",
        "offset": "0x290",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_100",
        "offset": "0x298",
        "size": "0x1",
        "type": "_BYTE"
      },
      {
        "name": "var_F8",
        "offset": "0x2a0",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_E8",
        "offset": "0x2b0",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_E0",
        "offset": "0x2b8",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_D0",
        "offset": "0x2c8",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_C0",
        "offset": "0x2d8",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_B0",
        "offset": "0x2e8",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_A0",
        "offset": "0x2f8",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_90",
        "offset": "0x308",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_80",
        "offset": "0x318",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_78",
        "offset": "0x320",
        "size": "0x1",
        "type": "_BYTE"
      },
      {
        "name": "var_68",
        "offset": "0x330",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_60",
        "offset": "0x338",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_58",
        "offset": "0x340",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_50",
        "offset": "0x348",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "__saved_registers",
        "offset": "0x398",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "__return_address",
        "offset": "0x3a0",
        "size": "0x8",
        "type": "_UNKNOWN *"
      },
      {
        "name": "arg_8",
        "offset": "0x3b0",
        "size": "0x8",
        "type": "_QWORD"
      }
    ],
    "return_type": "void",
    "arguments": [
      {
        "name": "arg0",
        "type": "_QWORD **"
      },
      {
        "name": "arg1",
        "type": "__int64"
      },
      {
        "name": "arg2",
        "type": "unsigned __int16 **"
      }
    ]
  },
  "instruction_count": 240,
  "total_instructions": 1503,
  "cursor": {
    "next": 960
  }
}
```
