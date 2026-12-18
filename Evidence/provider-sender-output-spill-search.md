# Creator output pointer spill

Windows Client 26.70.i64; AMD64; session ab1c78d6; 2026-12-18.

```json
{
  "n": 2,
  "hits": [
    {
      "addr": "0x1411c1dbb",
      "matches": [
        {
          "kind": "disasm",
          "text": ".text:00000001411C1DBB                 mov     [rbp+310h+var_1B8], rbx"
        }
      ],
      "function": "sub_1411C0E80",
      "segment": ".text"
    },
    {
      "addr": "0x1411c1e5c",
      "matches": [
        {
          "kind": "disasm",
          "text": ".text:00000001411C1E5C                 mov     rbx, [rbp+310h+var_1B8]"
        }
      ],
      "function": "sub_1411C0E80",
      "segment": ".text"
    }
  ],
  "cursor": {
    "done": true
  }
}
```
