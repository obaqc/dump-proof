# NetherNet scoped assembly: send-caller

Windows Client 26.70.i64; AMD64; session ab1c78d6; 2026-12-18.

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
        "start": "0x1422FCDF0",
        "end": "0x1422FCE40",
        "offset": 0,
        "count": 220,
        "max_scan_insns": 240,
        "allow_broad": false
      },
      "ranges": [
        {
          "start": "0x1422fcdf0",
          "end": "0x1422fce40"
        }
      ],
      "matches": [
        {
          "addr": "0x1422fcdf0",
          "disasm": "sub rcx, r8"
        },
        {
          "addr": "0x1422fcdf1",
          "disasm": "cmp rcx, 20h ; ' '"
        },
        {
          "addr": "0x1422fcdf5",
          "disasm": "jnb loc_1422FDA5E"
        },
        {
          "addr": "0x1422fcdfb",
          "disasm": "add rax, 28h ; '('"
        },
        {
          "addr": "0x1422fcdff",
          "disasm": "mov rdx, rax"
        },
        {
          "addr": "0x1422fce02",
          "disasm": "mov rcx, r8"
        },
        {
          "addr": "0x1422fce05",
          "disasm": "call sub_1500BAE10"
        },
        {
          "addr": "0x1422fce0a",
          "disasm": "mov rcx, [r12+0F8h]"
        },
        {
          "addr": "0x1422fce12",
          "disasm": "lea rdx, [rbp+820h+var_B0]"
        },
        {
          "addr": "0x1422fce19",
          "disasm": "lea r8, [rbp+820h+var_330]"
        },
        {
          "addr": "0x1422fce20",
          "disasm": "lea r9, [rbp+820h+var_100]"
        },
        {
          "addr": "0x1422fce27",
          "disasm": "call sub_1423720E0"
        },
        {
          "addr": "0x1422fce2c",
          "disasm": "nop"
        },
        {
          "addr": "0x1422fce2d",
          "disasm": "movups xmm0, [rbp+820h+var_F0]"
        },
        {
          "addr": "0x1422fce34",
          "disasm": "movaps [rbp+820h+var_180], xmm0"
        },
        {
          "addr": "0x1422fce3b",
          "disasm": "xorps xmm0, xmm0"
        },
        {
          "addr": "0x1422fce3e",
          "disasm": "movups [rbp+820h+var_F0], xmm0"
        }
      ],
      "count": 17,
      "cursor": {
        "done": true
      },
      "scanned": 17,
      "truncated": false,
      "next_start": null,
      "error": null
    }
  ]
}
```
