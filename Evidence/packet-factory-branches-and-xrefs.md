# Packet factory branch, Login table and incoming xrefs

Windows Client 26.70.i64; AMD64; session ab1c78d6. Bounded branch assembly, not a complete switch assembly capture.

```json
{
  "assembly": {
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
          "start": "0x142B65520",
          "end": "0x142B65554",
          "offset": 0,
          "count": 50,
          "max_scan_insns": 60,
          "allow_broad": false
        },
        "ranges": [
          {
            "start": "0x142b65520",
            "end": "0x142b65554"
          }
        ],
        "matches": [
          {
            "addr": "0x142b65520",
            "disasm": "push rsi"
          },
          {
            "addr": "0x142b65521",
            "disasm": "sub rsp, 20h"
          },
          {
            "addr": "0x142b65525",
            "disasm": "mov rsi, rcx"
          },
          {
            "addr": "0x142b65528",
            "disasm": "cmp edx, 170h; switch 369 cases"
          },
          {
            "addr": "0x142b6552e",
            "disasm": "ja short def_142B65540; jumptable 0000000142B65540 default case, cases 0,20,23,24,37,53,55,57,71,116,117,120,126-128,134,163,166,167,173,197,200-299,301,311,319,324,368"
          },
          {
            "addr": "0x142b65530",
            "disasm": "mov eax, edx"
          },
          {
            "addr": "0x142b65532",
            "disasm": "lea rcx, jpt_142B65540"
          },
          {
            "addr": "0x142b65539",
            "disasm": "movsxd rax, ds:(jpt_142B65540 - 1503BD888h)[rcx+rax*4]"
          },
          {
            "addr": "0x142b6553d",
            "disasm": "add rax, rcx"
          },
          {
            "addr": "0x142b65540",
            "disasm": "jmp rax; switch jump"
          },
          {
            "addr": "0x142b65542",
            "disasm": "xorps xmm0, xmm0; jumptable 0000000142B65540 default case, cases 0,20,23,24,37,53,55,57,71,116,117,120,126-128,134,163,166,167,173,197,200-299,301,311,319,324,368"
          },
          {
            "addr": "0x142b65545",
            "disasm": "movups xmmword ptr [rsi], xmm0"
          },
          {
            "addr": "0x142b65548",
            "disasm": "mov rax, rsi"
          },
          {
            "addr": "0x142b6554b",
            "disasm": "add rsp, 20h"
          },
          {
            "addr": "0x142b6554f",
            "disasm": "pop rsi"
          },
          {
            "addr": "0x142b65550",
            "disasm": "retn"
          },
          {
            "addr": "0x142b65551",
            "disasm": "mov rcx, rsi; jumptable 0000000142B65540 case 9"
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
      },
      {
        "query": {
          "mnem": null,
          "op0": null,
          "op1": null,
          "op2": null,
          "op_any": null,
          "func": null,
          "segment": null,
          "start": "0x142B66163",
          "end": "0x142B66170",
          "offset": 0,
          "count": 10,
          "max_scan_insns": 15,
          "allow_broad": false
        },
        "ranges": [
          {
            "start": "0x142b66163",
            "end": "0x142b66170"
          }
        ],
        "matches": [
          {
            "addr": "0x142b66163",
            "disasm": "call sub_142B71770"
          },
          {
            "addr": "0x142b66168",
            "disasm": "jmp loc_142B65548"
          },
          {
            "addr": "0x142b6616d",
            "disasm": "mov rcx, rsi; jumptable 0000000142B65540 case 39"
          }
        ],
        "count": 3,
        "cursor": {
          "done": true
        },
        "scanned": 3,
        "truncated": false,
        "next_start": null,
        "error": null
      }
    ]
  },
  "bytes": {
    "result": [
      {
        "addr": "0x1503BD700",
        "data": "0x10 0xdb 0xb8 0x42 0x1 0x0 0x0 0x0 0xd0 0x61 0x11 0x40 0x1 0x0 0x0 0x0 0xa0 0x44 0x22 0x45 0x1 0x0 0x0 0x0 0x30 0xfb 0xed 0x41 0x1 0x0 0x0 0x0 0xc0 0x39 0xb8 0x42 0x1 0x0 0x0 0x0 0xc0 0x44 0x22 0x45 0x1 0x0 0x0 0x0 0xe0 0x4a 0x22 0x45 0x1 0x0 0x0 0x0 0xe0 0xf2 0xed 0x41 0x1 0x0 0x0 0x0"
      },
      {
        "addr": "0x142B65520",
        "data": "0x56 0x48 0x83 0xec 0x20 0x48 0x89 0xce 0x81 0xfa 0x70 0x1 0x0 0x0 0x77 0x12 0x89 0xd0 0x48 0x8d 0xd 0x4f 0x83 0x85 0xd 0x48 0x63 0x4 0x81 0x48 0x1 0xc8"
      }
    ]
  },
  "xrefs": {
    "result": [
      {
        "target": "0x142B65520",
        "resolved_addr": "0x142b65520",
        "direction": "to",
        "xref_type": "any",
        "data": [
          {
            "direction": "to",
            "addr": "0x14203d1a6",
            "from": "0x14203d1a6",
            "to": "0x142b65520",
            "type": "code",
            "fn": {
              "addr": "0x14203c5b0",
              "name": "sub_14203C5B0",
              "size": "0x15e4"
            }
          },
          {
            "direction": "to",
            "addr": "0x142b68ced",
            "from": "0x142b68ced",
            "to": "0x142b65520",
            "type": "code",
            "fn": {
              "addr": "0x142b68420",
              "name": "sub_142B68420",
              "size": "0x1036"
            }
          },
          {
            "direction": "to",
            "addr": "0x142b6da22",
            "from": "0x142b6da22",
            "to": "0x142b65520",
            "type": "code",
            "fn": {
              "addr": "0x142b6c910",
              "name": "sub_142B6C910",
              "size": "0x2971"
            }
          },
          {
            "direction": "to",
            "addr": "0x1495bd52a",
            "from": "0x1495bd52a",
            "to": "0x142b65520",
            "type": "code",
            "fn": {
              "addr": "0x1495ba260",
              "name": "sub_1495BA260",
              "size": "0x403b"
            }
          },
          {
            "direction": "to",
            "addr": "0x153e6f2a0",
            "from": "0x153e6f2a0",
            "to": "0x142b65520",
            "type": "data",
            "fn": null
          }
        ],
        "next_offset": null,
        "total": 5,
        "error": null
      },
      {
        "target": "0x142B71770",
        "resolved_addr": "0x142b71770",
        "direction": "to",
        "xref_type": "any",
        "data": [
          {
            "direction": "to",
            "addr": "0x142b66163",
            "from": "0x142b66163",
            "to": "0x142b71770",
            "type": "code",
            "fn": {
              "addr": "0x142b65520",
              "name": "sub_142B65520",
              "size": "0xc67"
            }
          },
          {
            "direction": "to",
            "addr": "0x153e6f8b8",
            "from": "0x153e6f8b8",
            "to": "0x142b71770",
            "type": "data",
            "fn": null
          }
        ],
        "next_offset": null,
        "total": 2,
        "error": null
      },
      {
        "target": "0x142B6C910",
        "resolved_addr": "0x142b6c910",
        "direction": "to",
        "xref_type": "any",
        "data": [
          {
            "direction": "to",
            "addr": "0x142b67b7c",
            "from": "0x142b67b7c",
            "to": "0x142b6c910",
            "type": "code",
            "fn": {
              "addr": "0x142b67790",
              "name": "sub_142B67790",
              "size": "0x746"
            }
          },
          {
            "direction": "to",
            "addr": "0x142b8d1ff",
            "from": "0x142b8d1ff",
            "to": "0x142b6c910",
            "type": "code",
            "fn": {
              "addr": "0x142b8d1f0",
              "name": "sub_142B8D1F0",
              "size": "0x1d"
            }
          },
          {
            "direction": "to",
            "addr": "0x1512fe9b4",
            "from": "0x1512fe9b4",
            "to": "0x142b6c910",
            "type": "data",
            "fn": null
          },
          {
            "direction": "to",
            "addr": "0x153e6f630",
            "from": "0x153e6f630",
            "to": "0x142b6c910",
            "type": "data",
            "fn": null
          }
        ],
        "next_offset": null,
        "total": 4,
        "error": null
      },
      {
        "target": "0x145224640",
        "resolved_addr": "0x145224640",
        "direction": "to",
        "xref_type": "any",
        "data": [
          {
            "direction": "to",
            "addr": "0x1503bd748",
            "from": "0x1503bd748",
            "to": "0x145224640",
            "type": "data",
            "fn": null
          },
          {
            "direction": "to",
            "addr": "0x150c1767c",
            "from": "0x150c1767c",
            "to": "0x145224640",
            "type": "data",
            "fn": null
          },
          {
            "direction": "to",
            "addr": "0x15193299c",
            "from": "0x15193299c",
            "to": "0x145224640",
            "type": "data",
            "fn": null
          },
          {
            "direction": "to",
            "addr": "0x15401aa34",
            "from": "0x15401aa34",
            "to": "0x145224640",
            "type": "data",
            "fn": null
          }
        ],
        "next_offset": null,
        "total": 4,
        "error": null
      }
    ]
  }
}
```
