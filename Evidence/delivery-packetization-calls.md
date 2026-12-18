# Packetization function call instructions

Windows Client 26.70.i64; AMD64; session ab1c78d6. Call-only navigation, not complete control flow.

```json
{
  "result": [
    {
      "query": {
        "mnem": "call",
        "op0": null,
        "op1": null,
        "op2": null,
        "op_any": null,
        "func": "0x142B6C910",
        "segment": null,
        "start": null,
        "end": null,
        "offset": 0,
        "count": 400,
        "max_scan_insns": 10000,
        "allow_broad": false
      },
      "ranges": [
        {
          "start": "0x142b6c910",
          "end": "0x142b6f281"
        }
      ],
      "matches": [
        {
          "addr": "0x142b6c94d",
          "disasm": "call _Mtx_lock"
        },
        {
          "addr": "0x142b6c9a6",
          "disasm": "call _Query_perf_frequency"
        },
        {
          "addr": "0x142b6c9ae",
          "disasm": "call _Query_perf_counter"
        },
        {
          "addr": "0x142b6caab",
          "disasm": "call sub_1431B5630"
        },
        {
          "addr": "0x142b6cb34",
          "disasm": "call memcpy"
        },
        {
          "addr": "0x142b6cbe7",
          "disasm": "call _Query_perf_frequency"
        },
        {
          "addr": "0x142b6cbef",
          "disasm": "call _Query_perf_counter"
        },
        {
          "addr": "0x142b6cc20",
          "disasm": "call sub_141E69510"
        },
        {
          "addr": "0x142b6cce9",
          "disasm": "call cs:__guard_dispatch_icall_fptr"
        },
        {
          "addr": "0x142b6cd4a",
          "disasm": "call cs:__guard_dispatch_icall_fptr"
        },
        {
          "addr": "0x142b6cd60",
          "disasm": "call cs:__guard_dispatch_icall_fptr"
        },
        {
          "addr": "0x142b6cda9",
          "disasm": "call _Query_perf_frequency"
        },
        {
          "addr": "0x142b6cdb1",
          "disasm": "call _Query_perf_counter"
        },
        {
          "addr": "0x142b6cdf3",
          "disasm": "call cs:__guard_dispatch_icall_fptr"
        },
        {
          "addr": "0x142b6ce7a",
          "disasm": "call sub_1500BAE10"
        },
        {
          "addr": "0x142b6cf02",
          "disasm": "call sub_1500BAE10"
        },
        {
          "addr": "0x142b6cfd4",
          "disasm": "call sub_1500BAE10"
        },
        {
          "addr": "0x142b6d038",
          "disasm": "call cs:__guard_dispatch_icall_fptr"
        },
        {
          "addr": "0x142b6d0df",
          "disasm": "call sub_141112350"
        },
        {
          "addr": "0x142b6d156",
          "disasm": "call sub_140CE7680"
        },
        {
          "addr": "0x142b6d1a6",
          "disasm": "call sub_1408D8380"
        },
        {
          "addr": "0x142b6d1f5",
          "disasm": "call sub_1500BAE10"
        },
        {
          "addr": "0x142b6d20d",
          "disasm": "call sub_1408D8440"
        },
        {
          "addr": "0x142b6d3ea",
          "disasm": "call cs:__guard_dispatch_icall_fptr"
        },
        {
          "addr": "0x142b6d41f",
          "disasm": "call cs:__guard_dispatch_icall_fptr"
        },
        {
          "addr": "0x142b6d431",
          "disasm": "call sub_141320A60"
        },
        {
          "addr": "0x142b6d610",
          "disasm": "call sub_1500BAE10"
        },
        {
          "addr": "0x142b6d6ac",
          "disasm": "call sub_1500BAE10"
        },
        {
          "addr": "0x142b6d71e",
          "disasm": "call sub_1500BAE10"
        },
        {
          "addr": "0x142b6d7e3",
          "disasm": "call sub_141112350"
        },
        {
          "addr": "0x142b6d85a",
          "disasm": "call sub_140CE7680"
        },
        {
          "addr": "0x142b6d8a6",
          "disasm": "call sub_1408D8380"
        },
        {
          "addr": "0x142b6d8ed",
          "disasm": "call sub_1500BAE10"
        },
        {
          "addr": "0x142b6d90b",
          "disasm": "call sub_1408D8440"
        },
        {
          "addr": "0x142b6d961",
          "disasm": "call memcpy"
        },
        {
          "addr": "0x142b6d99b",
          "disasm": "call cs:__guard_dispatch_icall_fptr"
        },
        {
          "addr": "0x142b6d9d0",
          "disasm": "call sub_142B6FC90"
        },
        {
          "addr": "0x142b6da22",
          "disasm": "call sub_142B65520"
        },
        {
          "addr": "0x142b6da39",
          "disasm": "call _Query_perf_frequency"
        },
        {
          "addr": "0x142b6da41",
          "disasm": "call _Query_perf_counter"
        },
        {
          "addr": "0x142b6da8d",
          "disasm": "call sub_142B6FC90"
        },
        {
          "addr": "0x142b6db9a",
          "disasm": "call cs:__guard_dispatch_icall_fptr"
        },
        {
          "addr": "0x142b6dbbe",
          "disasm": "call cs:__guard_dispatch_icall_fptr"
        },
        {
          "addr": "0x142b6dbcf",
          "disasm": "call sub_142B71270"
        },
        {
          "addr": "0x142b6dbef",
          "disasm": "call cs:__guard_dispatch_icall_fptr"
        },
        {
          "addr": "0x142b6dc5f",
          "disasm": "call sub_1408D8440"
        },
        {
          "addr": "0x142b6dc98",
          "disasm": "call cs:__guard_dispatch_icall_fptr"
        },
        {
          "addr": "0x142b6dd10",
          "disasm": "call sub_1408D8440"
        },
        {
          "addr": "0x142b6dd71",
          "disasm": "call sub_1408E9DB0"
        },
        {
          "addr": "0x142b6ddc0",
          "disasm": "call sub_1500BAE10"
        },
        {
          "addr": "0x142b6de24",
          "disasm": "call sub_1408AF940"
        },
        {
          "addr": "0x142b6de66",
          "disasm": "call sub_1408D8380"
        },
        {
          "addr": "0x142b6deb4",
          "disasm": "call sub_1500BAE10"
        },
        {
          "addr": "0x142b6ded2",
          "disasm": "call sub_1408D8440"
        },
        {
          "addr": "0x142b6df40",
          "disasm": "call sub_1408D8440"
        },
        {
          "addr": "0x142b6df96",
          "disasm": "call sub_1408D8380"
        },
        {
          "addr": "0x142b6dfe4",
          "disasm": "call sub_1500BAE10"
        },
        {
          "addr": "0x142b6e002",
          "disasm": "call sub_1408D8440"
        },
        {
          "addr": "0x142b6e07c",
          "disasm": "call sub_140CE7680"
        },
        {
          "addr": "0x142b6e106",
          "disasm": "call sub_1408D8380"
        },
        {
          "addr": "0x142b6e154",
          "disasm": "call sub_1500BAE10"
        },
        {
          "addr": "0x142b6e172",
          "disasm": "call sub_1408D8440"
        },
        {
          "addr": "0x142b6e1af",
          "disasm": "call cs:__guard_dispatch_icall_fptr"
        },
        {
          "addr": "0x142b6e1c6",
          "disasm": "call cs:__guard_dispatch_icall_fptr"
        },
        {
          "addr": "0x142b6e214",
          "disasm": "call r10 ; _guard_dispatch_icall_nop"
        },
        {
          "addr": "0x142b6e24b",
          "disasm": "call cs:__guard_dispatch_icall_fptr"
        },
        {
          "addr": "0x142b6e287",
          "disasm": "call r10 ; _guard_dispatch_icall_nop"
        },
        {
          "addr": "0x142b6e2b7",
          "disasm": "call cs:__guard_dispatch_icall_fptr"
        },
        {
          "addr": "0x142b6e31c",
          "disasm": "call cs:__guard_dispatch_icall_fptr"
        },
        {
          "addr": "0x142b6e32d",
          "disasm": "call AcquireSRWLockShared"
        },
        {
          "addr": "0x142b6e33d",
          "disasm": "call ReleaseSRWLockShared"
        },
        {
          "addr": "0x142b6e38f",
          "disasm": "call sub_140BA4320"
        },
        {
          "addr": "0x142b6e3a4",
          "disasm": "call sub_140BA4320"
        },
        {
          "addr": "0x142b6e42b",
          "disasm": "call sub_1408E00A0"
        },
        {
          "addr": "0x142b6e45c",
          "disasm": "call sub_1408E0460"
        },
        {
          "addr": "0x142b6e4aa",
          "disasm": "call sub_140A440A0"
        },
        {
          "addr": "0x142b6e4e7",
          "disasm": "call sub_140F476E0"
        },
        {
          "addr": "0x142b6e4f4",
          "disasm": "call sub_1408AA4F0"
        },
        {
          "addr": "0x142b6e546",
          "disasm": "call r10 ; _guard_dispatch_icall_nop"
        },
        {
          "addr": "0x142b6e590",
          "disasm": "call sub_14296A6A0"
        },
        {
          "addr": "0x142b6e5ea",
          "disasm": "call cs:__guard_dispatch_icall_fptr"
        },
        {
          "addr": "0x142b6e616",
          "disasm": "call cs:__guard_dispatch_icall_fptr"
        },
        {
          "addr": "0x142b6e62f",
          "disasm": "call cs:__guard_dispatch_icall_fptr"
        },
        {
          "addr": "0x142b6e663",
          "disasm": "call cs:__guard_dispatch_icall_fptr"
        },
        {
          "addr": "0x142b6e67d",
          "disasm": "call cs:__guard_dispatch_icall_fptr"
        },
        {
          "addr": "0x142b6e696",
          "disasm": "call sub_142D41600"
        },
        {
          "addr": "0x142b6e783",
          "disasm": "call sub_140D044C0"
        },
        {
          "addr": "0x142b6e7c8",
          "disasm": "call sub_1500BAE10"
        },
        {
          "addr": "0x142b6e82b",
          "disasm": "call r10 ; _guard_dispatch_icall_nop"
        },
        {
          "addr": "0x142b6e88c",
          "disasm": "call sub_1500BAE10"
        },
        {
          "addr": "0x142b6e8c6",
          "disasm": "call sub_1408D8380"
        },
        {
          "addr": "0x142b6e91b",
          "disasm": "call sub_1500BAE10"
        },
        {
          "addr": "0x142b6e933",
          "disasm": "call sub_1408D8440"
        },
        {
          "addr": "0x142b6e947",
          "disasm": "call _Query_perf_frequency"
        },
        {
          "addr": "0x142b6e94f",
          "disasm": "call _Query_perf_counter"
        },
        {
          "addr": "0x142b6ea76",
          "disasm": "call sub_1408D8380"
        },
        {
          "addr": "0x142b6eacb",
          "disasm": "call sub_1500BAE10"
        },
        {
          "addr": "0x142b6eae9",
          "disasm": "call sub_1408D8440"
        },
        {
          "addr": "0x142b6eb0f",
          "disasm": "call cs:__guard_dispatch_icall_fptr"
        },
        {
          "addr": "0x142b6eb25",
          "disasm": "call cs:__guard_dispatch_icall_fptr"
        },
        {
          "addr": "0x142b6eb80",
          "disasm": "call sub_1500BAE10"
        },
        {
          "addr": "0x142b6eb96",
          "disasm": "call sub_141320A60"
        },
        {
          "addr": "0x142b6eba8",
          "disasm": "call sub_142B8D210"
        },
        {
          "addr": "0x142b6ec0d",
          "disasm": "call sub_1408AF940"
        },
        {
          "addr": "0x142b6ec25",
          "disasm": "call sub_142B8D310"
        },
        {
          "addr": "0x142b6ec8a",
          "disasm": "call sub_1408AF940"
        },
        {
          "addr": "0x142b6ecbf",
          "disasm": "call sub_1408D8380"
        },
        {
          "addr": "0x142b6ed0d",
          "disasm": "call sub_1500BAE10"
        },
        {
          "addr": "0x142b6ed2b",
          "disasm": "call sub_1408D8440"
        },
        {
          "addr": "0x142b6ed4a",
          "disasm": "call sub_142B6FC90"
        },
        {
          "addr": "0x142b6ed73",
          "disasm": "call cs:__guard_dispatch_icall_fptr"
        },
        {
          "addr": "0x142b6ed8d",
          "disasm": "call cs:__guard_dispatch_icall_fptr"
        },
        {
          "addr": "0x142b6ee6e",
          "disasm": "call sub_142B6FA00"
        },
        {
          "addr": "0x142b6eeb4",
          "disasm": "call sub_1500BAE10"
        },
        {
          "addr": "0x142b6eedb",
          "disasm": "call cs:__guard_dispatch_icall_fptr"
        },
        {
          "addr": "0x142b6eef1",
          "disasm": "call cs:__guard_dispatch_icall_fptr"
        },
        {
          "addr": "0x142b6ef15",
          "disasm": "call cs:__guard_dispatch_icall_fptr"
        },
        {
          "addr": "0x142b6ef23",
          "disasm": "call sub_141941620"
        },
        {
          "addr": "0x142b6ef3f",
          "disasm": "call sub_141320A60"
        },
        {
          "addr": "0x142b6efbf",
          "disasm": "call memcpy"
        },
        {
          "addr": "0x142b6f105",
          "disasm": "call sub_142B8CF80"
        },
        {
          "addr": "0x142b6f112",
          "disasm": "call sub_1500BAE10"
        },
        {
          "addr": "0x142b6f141",
          "disasm": "call sub_142B8CF80"
        },
        {
          "addr": "0x142b6f14e",
          "disasm": "call sub_1500BAE10"
        },
        {
          "addr": "0x142b6f1dd",
          "disasm": "call sub_1500BAE10"
        },
        {
          "addr": "0x142b6f1e9",
          "disasm": "call sub_1431B5990"
        },
        {
          "addr": "0x142b6f207",
          "disasm": "call cs:__guard_dispatch_icall_fptr"
        },
        {
          "addr": "0x142b6f214",
          "disasm": "call _Mtx_unlock"
        },
        {
          "addr": "0x142b6f234",
          "disasm": "call sub_1408ADBD0"
        },
        {
          "addr": "0x142b6f24c",
          "disasm": "call cs:_invoke_watson"
        },
        {
          "addr": "0x142b6f253",
          "disasm": "call sub_1408AA080"
        },
        {
          "addr": "0x142b6f259",
          "disasm": "call sub_1408AA080"
        },
        {
          "addr": "0x142b6f264",
          "disasm": "call ?_Throw_Cpp_error@std@@YAXH@Z; std::_Throw_Cpp_error(int)"
        },
        {
          "addr": "0x142b6f27a",
          "disasm": "call ?_Throw_Cpp_error@std@@YAXH@Z; std::_Throw_Cpp_error(int)"
        }
      ],
      "count": 134,
      "cursor": {
        "done": true
      },
      "scanned": 2189,
      "truncated": false,
      "next_start": null,
      "error": null
    }
  ]
}
```
