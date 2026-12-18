# Packet dispatch bytes and xrefs

Database C:\Users\knife\Downloads\Windows Client 26.70\Windows Client 26.70.i64; AMD64; session ab1c78d6. Function entry regions contain 32 bytes each.

```json
{
  "bytes": {
    "result": [
      {
        "addr": "0x142B65520",
        "data": "0x56 0x48 0x83 0xec 0x20 0x48 0x89 0xce 0x81 0xfa 0x70 0x1 0x0 0x0 0x77 0x12 0x89 0xd0 0x48 0x8d 0xd 0x4f 0x83 0x85 0xd 0x48 0x63 0x4 0x81 0x48 0x1 0xc8"
      },
      {
        "addr": "0x142B6C910",
        "data": "0x55 0x41 0x57 0x41 0x56 0x41 0x55 0x41 0x54 0x56 0x57 0x53 0x48 0x81 0xec 0x58 0x5 0x0 0x0 0x48 0x8d 0xac 0x24 0x80 0x0 0x0 0x0 0xf 0x29 0xb5 0xc0 0x4"
      },
      {
        "addr": "0x142B96330",
        "data": "0x48 0x83 0xec 0x38 0x4c 0x89 0xc1 0x48 0x8b 0x5 0x42 0xef 0xd2 0x10 0x48 0x31 0xe0 0x48 0x89 0x44 0x24 0x30 0x49 0x8b 0x1 0xf 0x57 0xc0 0xf 0x29 0x44 0x24"
      },
      {
        "addr": "0x14110F1F0",
        "data": "0x55 0x56 0x57 0x53 0x48 0x81 0xec 0x18 0x1 0x0 0x0 0x48 0x8d 0xac 0x24 0x80 0x0 0x0 0x0 0x48 0xc7 0x85 0x90 0x0 0x0 0x0 0xfe 0xff 0xff 0xff 0x48 0x89"
      },
      {
        "addr": "0x1503BC670",
        "data": "0x0 0x3 0x9 0x40 0x1 0x0 0x0 0x0 0x30 0x63 0xb9 0x42 0x1 0x0 0x0 0x0"
      }
    ]
  },
  "xrefs": {
    "result": [
      {
        "target": "0x142B96330",
        "resolved_addr": "0x142b96330",
        "direction": "to",
        "xref_type": "any",
        "data": [
          {
            "direction": "to",
            "addr": "0x1503bc678",
            "from": "0x1503bc678",
            "to": "0x142b96330",
            "type": "data",
            "fn": null
          },
          {
            "direction": "to",
            "addr": "0x150bf98bc",
            "from": "0x150bf98bc",
            "to": "0x142b96330",
            "type": "data",
            "fn": null
          },
          {
            "direction": "to",
            "addr": "0x153e7143c",
            "from": "0x153e7143c",
            "to": "0x142b96330",
            "type": "data",
            "fn": null
          }
        ],
        "next_offset": null,
        "total": 3,
        "error": null
      },
      {
        "target": "0x14110F1F0",
        "resolved_addr": "0x14110f1f0",
        "direction": "to",
        "xref_type": "any",
        "data": [
          {
            "direction": "to",
            "addr": "0x150286940",
            "from": "0x150286940",
            "to": "0x14110f1f0",
            "type": "data",
            "fn": null
          },
          {
            "direction": "to",
            "addr": "0x15031cd28",
            "from": "0x15031cd28",
            "to": "0x14110f1f0",
            "type": "data",
            "fn": null
          },
          {
            "direction": "to",
            "addr": "0x150be1314",
            "from": "0x150be1314",
            "to": "0x14110f1f0",
            "type": "data",
            "fn": null
          },
          {
            "direction": "to",
            "addr": "0x150eb61fc",
            "from": "0x150eb61fc",
            "to": "0x14110f1f0",
            "type": "data",
            "fn": null
          },
          {
            "direction": "to",
            "addr": "0x153d4b160",
            "from": "0x153d4b160",
            "to": "0x14110f1f0",
            "type": "data",
            "fn": null
          }
        ],
        "next_offset": null,
        "total": 5,
        "error": null
      },
      {
        "target": "0x143EE01A0",
        "resolved_addr": "0x143ee01a0",
        "direction": "to",
        "xref_type": "any",
        "data": [
          {
            "direction": "to",
            "addr": "0x141287c9e",
            "from": "0x141287c9e",
            "to": "0x143ee01a0",
            "type": "code",
            "fn": {
              "addr": "0x141285b90",
              "name": "sub_141285B90",
              "size": "0x2915"
            }
          },
          {
            "direction": "to",
            "addr": "0x15163a710",
            "from": "0x15163a710",
            "to": "0x143ee01a0",
            "type": "data",
            "fn": null
          },
          {
            "direction": "to",
            "addr": "0x153f4ea34",
            "from": "0x153f4ea34",
            "to": "0x143ee01a0",
            "type": "data",
            "fn": null
          }
        ],
        "next_offset": null,
        "total": 3,
        "error": null
      },
      {
        "target": "0x1479C1AF0",
        "resolved_addr": "0x1479c1af0",
        "direction": "to",
        "xref_type": "any",
        "data": [
          {
            "direction": "to",
            "addr": "0x143ee01c9",
            "from": "0x143ee01c9",
            "to": "0x1479c1af0",
            "type": "code",
            "fn": {
              "addr": "0x143ee01a0",
              "name": "sub_143EE01A0",
              "size": "0x51f"
            }
          },
          {
            "direction": "to",
            "addr": "0x151ffbe64",
            "from": "0x151ffbe64",
            "to": "0x1479c1af0",
            "type": "data",
            "fn": null
          },
          {
            "direction": "to",
            "addr": "0x1541f7998",
            "from": "0x1541f7998",
            "to": "0x1479c1af0",
            "type": "data",
            "fn": null
          }
        ],
        "next_offset": null,
        "total": 3,
        "error": null
      },
      {
        "target": "0x1479720D0",
        "resolved_addr": "0x1479720d0",
        "direction": "to",
        "xref_type": "any",
        "data": [
          {
            "direction": "to",
            "addr": "0x1505b39f0",
            "from": "0x1505b39f0",
            "to": "0x1479720d0",
            "type": "data",
            "fn": null
          },
          {
            "direction": "to",
            "addr": "0x150c3d924",
            "from": "0x150c3d924",
            "to": "0x1479720d0",
            "type": "data",
            "fn": null
          }
        ],
        "next_offset": null,
        "total": 2,
        "error": null
      },
      {
        "target": "0x143FDAA70",
        "resolved_addr": "0x143fdaa70",
        "direction": "to",
        "xref_type": "any",
        "data": [
          {
            "direction": "to",
            "addr": "0x15045f738",
            "from": "0x15045f738",
            "to": "0x143fdaa70",
            "type": "data",
            "fn": null
          },
          {
            "direction": "to",
            "addr": "0x150c09c28",
            "from": "0x150c09c28",
            "to": "0x143fdaa70",
            "type": "data",
            "fn": null
          },
          {
            "direction": "to",
            "addr": "0x153f58b8c",
            "from": "0x153f58b8c",
            "to": "0x143fdaa70",
            "type": "data",
            "fn": null
          }
        ],
        "next_offset": null,
        "total": 3,
        "error": null
      }
    ]
  }
}
```
