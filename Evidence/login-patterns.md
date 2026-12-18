# IDA capture: login-patterns

Database: Windows Client 26.70.i64; session ab1c78d6.

```json
{
  "result": [
    {
      "query": "0x145224d60",
      "addr": "0x145224d60",
      "name": "sub_145224D60",
      "signature": "56 48 81 EC A0 00 00 00 48 89 CE E8 ? ? ? ? 48 8D 4E ? E8 ? ? ? ? 81 78 ? ? ? ? ? 75 ? 48 8B 40 ? 48 85 C0 74 ? 48 8B 48 ? 48 83 78 ? ? 72 ? 48 8B 40 ? EB ? 48 8D 05 ? ? ? ? 48 89 44 24 ? 48 C7 44 24 ? ? ? ? ? EB ? 48 83 C0 18 48 89 44 24 ? 48 89 4C 24 ? C6 44 24 ? ? C7 44 24 ? ? ? ? ? 48 8D 4C 24 ? 4C 8D 4C 24 ? 48 89 F2 41 B8 8A AC D1 54",
      "format": "ida"
    },
    {
      "query": "0x1452244a0",
      "addr": "0x1452244a0",
      "name": "sub_1452244A0",
      "signature": "48 89 D0 48 8D 0D ? ? ? ? 48 89 0A 48 C7 42 ? ? ? ? ? C3 CC CC CC CC CC CC CC CC CC CC 55 41 57 41 56 56 57 53 48 83 EC 68 48 8D 6C 24 ? 48 C7 45 ? ? ? ? ? 4D 89 CE",
      "format": "ida"
    }
  ]
}
```
