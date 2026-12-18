# RequestNetworkSettings primitive and dispatch leads

Windows Client 26.70.i64; AMD64; session ab1c78d6; 2026-12-17. Scoped search; independent output candidates require actual object-flow evidence.

```json
{
  "primitiveSearch": {
    "result": [
      {
        "query": {
          "mnem": "bswap",
          "op0": null,
          "op1": null,
          "op2": null,
          "op_any": null,
          "func": null,
          "segment": null,
          "start": "0x141100000",
          "end": "0x141120000",
          "offset": 0,
          "count": 80,
          "max_scan_insns": 40000,
          "allow_broad": false
        },
        "ranges": [
          {
            "start": "0x141100000",
            "end": "0x141120000"
          }
        ],
        "matches": [
          {
            "addr": "0x141110796",
            "disasm": "bswap eax",
            "fn": {
              "addr": "0x141110730",
              "name": "sub_141110730",
              "size": "0x1a1"
            }
          },
          {
            "addr": "0x141110a37",
            "disasm": "bswap edx",
            "fn": {
              "addr": "0x141110a20",
              "name": "sub_141110A20",
              "size": "0xaa"
            }
          }
        ],
        "count": 2,
        "cursor": {
          "done": true
        },
        "scanned": 33203,
        "truncated": false,
        "next_start": null,
        "error": null
      }
    ]
  },
  "bytes": {
    "result": [
      {
        "addr": "0x1505A5C88",
        "data": "0x80 0x33 0x65 0x47 0x1 0x0 0x0 0x0"
      },
      {
        "addr": "0x146C7D7E0",
        "data": "0x5c 0x41 0x5e 0x41 0x5f 0x5d 0xc3 0x48 0x8d 0x95 0xe0 0x0 0x0 0x0 0x48 0x89 0xd9 0xe8 0x3a 0x2f 0x49 0xfa 0xf 0xb6 0x85 0x20 0x1 0x0 0x0 0x88 0x85 0x80 0x1 0x0 0x0 0x84 0xc0 0x74 0x27 0x8b 0x85 0xe0 0x0 0x0 0x0 0x3d 0xd3 0x8 0x0 0x0 0x74 0x8 0x48 0x8b 0x4b 0x30 0x48 0x89 0x4b 0x38 0xc6 0x85 0xd0 0x0"
      },
      {
        "addr": "0x146C7CBB0",
        "data": "0x41 0x57 0x41 0x56 0x56 0x57 0x53 0x48 0x83 0xec 0x20 0x4c 0x89 0xcb 0x4c 0x89 0xc7 0x48 0x89 0xd6 0x49 0x89 0xcf 0x48 0x8b 0x1 0x48 0x8b 0x40 0x60 0xff 0x15"
      },
      {
        "addr": "0x146C7D720",
        "data": "0x55 0x41 0x57 0x41 0x56 0x41 0x54 0x56 0x57 0x53 0x48 0x81 0xec 0x50 0x2 0x0 0x0 0x48 0x8d 0xac 0x24 0x80 0x0 0x0 0x0 0x44 0xf 0x29 0x8d 0xc0 0x1 0x0"
      },
      {
        "addr": "0x142B97A40",
        "data": "0x4c 0x89 0xc1 0x4d 0x8b 0x1 0x48 0x8b 0x1 0x48 0x8b 0x80 0x8 0x2 0x0 0x0 0x4c 0x8b 0xd 0xb9 0xf5 0x12 0xe 0x49 0xff 0xe1 0xcc 0xcc 0xcc 0xcc 0xcc 0xcc"
      }
    ]
  },
  "xrefs": {
    "result": [
      {
        "addr": "0x1505658F0",
        "xrefs": [
          {
            "addr": "0x142b7cf4e",
            "type": "data",
            "fn": {
              "addr": "0x142b7cec0",
              "name": "sub_142B7CEC0",
              "size": "0x102"
            }
          },
          {
            "addr": "0x143ee124d",
            "type": "data",
            "fn": {
              "addr": "0x143ee1170",
              "name": "sub_143EE1170",
              "size": "0x122"
            }
          },
          {
            "addr": "0x146d51f18",
            "type": "data",
            "fn": {
              "addr": "0x146d51e50",
              "name": "sub_146D51E50",
              "size": "0x16d"
            }
          },
          {
            "addr": "0x146d52111",
            "type": "data",
            "fn": {
              "addr": "0x146d52060",
              "name": "sub_146D52060",
              "size": "0x14b"
            }
          },
          {
            "addr": "0x146d5254e",
            "type": "data",
            "fn": {
              "addr": "0x146d524e0",
              "name": "sub_146D524E0",
              "size": "0xbd"
            }
          },
          {
            "addr": "0x146d53113",
            "type": "data",
            "fn": {
              "addr": "0x146d53050",
              "name": "sub_146D53050",
              "size": "0x2e2"
            }
          }
        ],
        "more": false,
        "xref_count": 6
      },
      {
        "addr": "0x1538FA2A0",
        "xrefs": [
          {
            "addr": "0x142b7cf67",
            "type": "data",
            "fn": {
              "addr": "0x142b7cec0",
              "name": "sub_142B7CEC0",
              "size": "0x102"
            }
          }
        ],
        "more": false,
        "xref_count": 1
      },
      {
        "addr": "0x142B97A40",
        "xrefs": [
          {
            "addr": "0x1503bd008",
            "type": "data",
            "fn": null
          },
          {
            "addr": "0x150bf9b1c",
            "type": "data",
            "fn": null
          }
        ],
        "more": false,
        "xref_count": 2
      },
      {
        "addr": "0x146C7CBB0",
        "xrefs": [
          {
            "addr": "0x150565918",
            "type": "data",
            "fn": null
          },
          {
            "addr": "0x150c30b2c",
            "type": "data",
            "fn": null
          },
          {
            "addr": "0x154151fc0",
            "type": "data",
            "fn": null
          }
        ],
        "more": false,
        "xref_count": 3
      },
      {
        "addr": "0x146C7D720",
        "xrefs": [
          {
            "addr": "0x150565970",
            "type": "data",
            "fn": null
          },
          {
            "addr": "0x150c30b3c",
            "type": "data",
            "fn": null
          },
          {
            "addr": "0x151d9d55c",
            "type": "data",
            "fn": null
          },
          {
            "addr": "0x154152074",
            "type": "data",
            "fn": null
          }
        ],
        "more": false,
        "xref_count": 4
      }
    ]
  }
}
```
