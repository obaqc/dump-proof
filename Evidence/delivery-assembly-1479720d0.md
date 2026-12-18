# Complete assembly capture

Windows Client 26.70.i64; AMD64; session ab1c78d6. Actual array lengths, advancing cursors and final done checked.

```json
{
  "addr": "0x1479720D0",
  "pages": [
    {
      "addr": "0x1479720D0",
      "asm": {
        "name": "sub_1479720D0",
        "start_ea": "0x1479720d0",
        "segment": ".text",
        "lines": [
          {
            "addr": "1479720d0",
            "instruction": "mov rax, [rcx+200h]",
            "label": "sub_1479720D0"
          },
          {
            "addr": "1479720d7",
            "instruction": "retn"
          }
        ],
        "stack_frame": [
          {
            "name": "__return_address",
            "offset": "0x0",
            "size": "0x8",
            "type": "_UNKNOWN *"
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
      "instruction_count": 2,
      "total_instructions": null,
      "cursor": {
        "done": true
      }
    }
  ]
}
```
