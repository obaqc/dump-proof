# NetherNet resumed survey

Windows Client 26.70.i64; AMD64; IDA session 5a58d8ce; 2026-12-18.

```json
{
  "metadata": {
    "path": "C:\\Users\\knife\\Downloads\\Windows Client 26.70\\Windows Client 26.70.i64",
    "module": "Minecraft.Windows.exe",
    "arch": "64",
    "base_address": "0x140000000",
    "image_size": "0x149c6000",
    "md5": "unavailable",
    "sha256": "unavailable"
  },
  "statistics": {
    "total_functions": 383023,
    "named_functions": 511,
    "library_functions": 226,
    "unnamed_functions": 382286,
    "total_strings": 80134,
    "total_segments": 9
  },
  "segments": [
    {
      "name": ".text",
      "start": "0x140001000",
      "end": "0x1500cd000",
      "size": "0x100cc000",
      "permissions": "rx"
    },
    {
      "name": ".rdata",
      "start": "0x1500cd000",
      "end": "0x150cccb70",
      "size": "0xbffb70",
      "permissions": "r"
    },
    {
      "name": ".idata",
      "start": "0x150cccb70",
      "end": "0x150ccede0",
      "size": "0x2270",
      "permissions": "r"
    },
    {
      "name": ".rdata",
      "start": "0x150ccede0",
      "end": "0x1538c5000",
      "size": "0x2bf6220",
      "permissions": "r"
    },
    {
      "name": ".data",
      "start": "0x1538c5000",
      "end": "0x153cad000",
      "size": "0x3e8000",
      "permissions": "rw"
    },
    {
      "name": ".pdata",
      "start": "0x153cad000",
      "end": "0x1548bc000",
      "size": "0xc0f000",
      "permissions": "r"
    },
    {
      "name": ".tls",
      "start": "0x1548bc000",
      "end": "0x1548bf000",
      "size": "0x3000",
      "permissions": "rw"
    },
    {
      "name": ".xbld",
      "start": "0x1548bf000",
      "end": "0x1548c0000",
      "size": "0x1000",
      "permissions": "rw"
    },
    {
      "name": "malloc_h",
      "start": "0x1548c0000",
      "end": "0x1548c1000",
      "size": "0x1000",
      "permissions": "rx"
    }
  ],
  "entrypoints": [
    {
      "addr": "0x15028b9a0",
      "name": "?BUILD_ID@stamp@@3QEBDEB",
      "ordinal": 1
    },
    {
      "addr": "0x15028b9a8",
      "name": "?GIT_BRANCH@stamp@@3QEBDEB",
      "ordinal": 2
    },
    {
      "addr": "0x15028b9b8",
      "name": "?GIT_COMMIT_TIME@stamp@@3_JB",
      "ordinal": 3
    },
    {
      "addr": "0x15028b9b0",
      "name": "?GIT_SHA@stamp@@3QEBDEB",
      "ordinal": 4
    },
    {
      "addr": "0x15028b9c0",
      "name": "?MERGE_BASE_SHA@stamp@@3QEBDEB",
      "ordinal": 5
    },
    {
      "addr": "0x1538fcaac",
      "name": "AmdPowerXpressRequestHighPerformance",
      "ordinal": 6
    },
    {
      "addr": "0x1538fcaa8",
      "name": "NvOptimusEnablement",
      "ordinal": 7
    },
    {
      "addr": "0x141320650",
      "name": "initMallocRedirect",
      "ordinal": 8
    },
    {
      "addr": "0x1500c4dc0",
      "name": "TlsCallback_0",
      "ordinal": 5637950912
    },
    {
      "addr": "0x1500c3ee0",
      "name": "TlsCallback_1",
      "ordinal": 5637947104
    },
    {
      "addr": "0x1500ca1b0",
      "name": "start",
      "ordinal": 5637972400
    }
  ],
  "_note": "Binary has 383023 functions; xref analysis was limited to the first 10000 for performance."
}
```
