# Provider callable member navigation

Windows Client 26.70.i64; AMD64; session ab1c78d6; 2026-12-18. Byte searches are navigation only.

LIMITATION: this initial attempt did not check actual returned hit-array lengths against the reported counts before filtering. Its zero filtered hits do not establish absence. The subsequently saved callable installation/transfer and `sub_147952F40` assembly supersede it for the provider identity question.

```json
{
  "patterns": [
    {
      "pattern": "48 8B ?? 40 01 00 00",
      "n": 9994,
      "cursor": {
        "done": true
      }
    },
    {
      "pattern": "49 8B ?? 40 01 00 00",
      "n": 148,
      "cursor": {
        "done": true
      }
    },
    {
      "pattern": "4C 8B ?? 40 01 00 00",
      "n": 2065,
      "cursor": {
        "done": true
      }
    }
  ],
  "filteredRange": [
    "0x147930000",
    "0x147980000"
  ],
  "hits": [],
  "functions": {}
}
```
