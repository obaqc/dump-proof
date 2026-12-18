# Creator output register search

Windows Client 26.70.i64; AMD64; session ab1c78d6; 2026-12-18. Scoped listing search; confirms saved output pointer setup and store.

```json
{
  "n": 3,
  "hits": [
    {
      "addr": "0x1411c0eb3",
      "matches": [
        {
          "kind": "disasm",
          "text": ".text:00000001411C0EB3                 mov     rbx, rdx"
        }
      ],
      "function": "sub_1411C0E80",
      "segment": ".text"
    },
    {
      "addr": "0x1411c1aa3",
      "matches": [
        {
          "kind": "disasm",
          "text": ".text:00000001411C1AA3                 mov     [rbx], r12"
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
