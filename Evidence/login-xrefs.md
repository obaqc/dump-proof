# IDA capture: login-xrefs

Database: Windows Client 26.70.i64; session ab1c78d6.

```json
{
  "result": [
    {
      "target": "0x1452244A0",
      "resolved_addr": "0x1452244a0",
      "direction": "to",
      "xref_type": "any",
      "data": [
        {
          "direction": "to",
          "addr": "0x1503bd710",
          "from": "0x1503bd710",
          "to": "0x1452244a0",
          "type": "data",
          "fn": null
        },
        {
          "direction": "to",
          "addr": "0x150c17674",
          "from": "0x150c17674",
          "to": "0x1452244a0",
          "type": "data",
          "fn": null
        }
      ],
      "next_offset": null,
      "total": 2,
      "error": null
    },
    {
      "target": "0x145224d60",
      "resolved_addr": "0x145224d60",
      "direction": "to",
      "xref_type": "any",
      "data": [
        {
          "direction": "to",
          "addr": "0x145224bbb",
          "from": "0x145224bbb",
          "to": "0x145224d60",
          "type": "code",
          "fn": {
            "addr": "0x145224ae0",
            "name": "sub_145224AE0",
            "size": "0x1bf"
          }
        },
        {
          "direction": "to",
          "addr": "0x145224f61",
          "from": "0x145224f61",
          "to": "0x145224d60",
          "type": "code",
          "fn": {
            "addr": "0x145224e80",
            "name": "sub_145224E80",
            "size": "0x208"
          }
        },
        {
          "direction": "to",
          "addr": "0x1452260b0",
          "from": "0x1452260b0",
          "to": "0x145224d60",
          "type": "code",
          "fn": {
            "addr": "0x145225f90",
            "name": "sub_145225F90",
            "size": "0x6fc"
          }
        },
        {
          "direction": "to",
          "addr": "0x14a0c2a38",
          "from": "0x14a0c2a38",
          "to": "0x145224d60",
          "type": "code",
          "fn": {
            "addr": "0x14a0c2730",
            "name": "sub_14A0C2730",
            "size": "0x7aa"
          }
        },
        {
          "direction": "to",
          "addr": "0x15401aaa0",
          "from": "0x15401aaa0",
          "to": "0x145224d60",
          "type": "data",
          "fn": null
        }
      ],
      "next_offset": null,
      "total": 5,
      "error": null
    }
  ]
}
```
