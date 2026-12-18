# Signaling conversion and transport boundaries

Database: `Windows Client 26.70.i64`, AMD64, session `ab1c78d6`. Provisional RVAs use `0x140000000`. This page uses descriptive roles and retains IDA symbols. [Confidence policy](../Evidence/Index.md).

## Observed construction and conversion

CONFIRMED path in `sub_1422FBFF0` (VA `0x1422FBFF0`, RVA `0x22FBFF0`):

1. Convert one input identity-like object with `sub_14296A6A0` at `0x1422FC550` and supply the resulting string and copied source string to `sub_142319A80` at `0x1422FC568`.
2. Install generic conversion context/vtables and an inner-object descriptor callback `sub_142371040`; invoke `sub_142C7DEA0` at `0x1422FC7CA`.
3. On conversion success, obtain string-like output via `sub_140B4E930`. Format two words from the matched peer record (`+40`, `+48`) as hyphenated hexadecimal and construct the outer message with `sub_142319CF0` at `0x1422FC986`.
4. Invoke `sub_142371820` at `0x1422FCA78` to convert the outer object. That function installs descriptor callback `sub_142373340`, calls `sub_142C7DEA0` at `0x142371A95`, and sets output presence byte `+32` on success at `0x142371AE9`.
5. Optionally call an observer through vtable `+8` at `0x1422FCC39`. Its source buffers and call site are observed; whether this is telemetry, logging or transport notification remains UNKNOWN.
6. Invoke `sub_1423720E0` at `0x1422FCE0A` on the successful path; continue into asynchronous result/task construction.

Evidence: [complete send pseudocode](../Evidence/function-1422fbff0.md), [complete send assembly](../Evidence/full-assembly-1422fbff0.md), [outer conversion pseudocode](../Evidence/function-142371820.md), [outer conversion assembly](../Evidence/full-assembly-142371820.md), [constructor xrefs](../Evidence/login-pass-xrefs.md). Inner constructor VA/RVA `0x142319A80` / `0x2319A80`; outer `0x142319CF0` / `0x2319CF0`. [Inner constructor](../Evidence/function-142319a80.md), [outer constructor](../Evidence/function-142319cf0.md), [outer assembly](../Evidence/full-assembly-142319cf0.md).

INFERRED: this converts an inner signaling object into string content carried by an outer service message. The exact JSON schema and concrete backend remain UNKNOWN: `sub_142371040` and `sub_142373340` manage typed storage and cannot alone be treated as JSON writers. Their operation switches perform copy/move/type-descriptor work. The literals `Signaling_WebRtc_v1_0` and `Signaling_SendClientMessage_v1_0` are confirmed; keys such as `method`, `params`, `id`, `to`, `message` or `jsonrpc` have not been established by these constructors. No working JSON-RPC example is asserted here.

## Current boundary map

```mermaid
flowchart TD
    A[Input identities and source string] --> B[sub_142319A80: inner object]
    B --> C[sub_142C7DEA0: conversion]
    C --> D[sub_142319CF0: outer object]
    D --> E[sub_142371820: optional string result]
    E --> F[sub_1423720E0: next send path]
    F -. unresolved .-> G[Service transport]
    G -. unresolved .-> H[Remote signaling delivery]
```

Solid edges correspond to observed local calls/data flow; dashed edges are investigation targets. No edge here establishes packet batching, game encryption or a specific WebSocket frame.

## Historical claims awaiting verification

The preserved [nethernet.md](nethernet.md) describes service endpoints, JSON-RPC response keys, `TYPE CONNECTION_ID DATA` signal text, WebRTC channels, fragment prefixes, SDP identity assertions and discovery cryptography. The preserved [bedrock-wire.md](bedrock-wire.md) describes packet headers, batch compression, checksums and encryption. These remain UNKNOWN in this audit unless a specific observation above independently supports a limited part of a claim.

To validate the historical claims, trace endpoint strings into request setup; signaling receive parsers into method dispatch; WebRTC/SCTP channel creation into receive/send callbacks; and game-network adapters into compression/encryption primitives. A method-name string establishes neither reliability nor remote trust policy. A compression/encryption algorithm used by discovery need not be used by game batches.
