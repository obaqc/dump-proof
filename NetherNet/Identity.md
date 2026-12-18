# SDP identity envelope, parsing and fingerprint representation

Database `Windows Client 26.70.i64`, AMD64, IDA session `ab1c78d6`, examined 2026-12-18; base `0x140000000`. This page documents the actual local SDP/identity representation and parser. Parsing an assertion is separate from authenticating it. The historical ES384/token recipe remains unproven until its signing/verifying callbacks are resolved.

## Entry points

| VA / RVA | Observed role | Evidence |
| --- | --- | --- |
| `0x142964CD0` / `0x2964CD0` | Obtain local SDP, derive fingerprint JSON, invoke identity-provider callbacks, build four-string optional result | [Pseudocode](../Evidence/nethernet-expanded-function-142964cd0.md) |
| `0x142965480` / `0x2965480` | Build JSON object with `fingerprint` array, each element containing `algorithm` and `digest` | [Pseudocode](../Evidence/nethernet-expanded-function-142965480.md) |
| `0x142965E70` / `0x2965E70` | Scan remote SDP identity attribute, decode and parse envelope, require fields, derive remote fingerprint JSON | [Pseudocode](../Evidence/nethernet-expanded-function-142965e70.md), [assembly page 0](../Evidence/nethernet-expanded-assembly-142965e70-0.md) and pages at offsets 240, 480, 720, 960, 1200; 1,276 checked instructions |

Source diagnostic paths in these routines identify `handheld/src-deps/NetherNet/src/IdentityAssertion.cpp`. That source identity does not supply missing callback signatures or cryptographic guarantees.

## Remote SDP attribute scan

CONFIRMED in `sub_142965E70`:

1. Split SDP into 32-byte string-like entries using `sub_140D17270` with callback `sub_140D15F50` (`0x142965F0A`). The exact line-separator acceptance must be read from those helpers; no uninspected CR/LF grammar is invented here.
2. Scan entries until one has at least 11 bytes and matches ASCII `a=identity:` case-insensitively (`0x142965F52`–`0x1429660B7`). The loop stops on the first matching entry in this path.
3. Compute encoded payload length `line_length - 11`; reject the path if it is **`>= 0x15559`** (`0x1429660BD` / `0x1429660C8`). Thus the observed accepted encoded length is at most `0x15558` bytes. This is an encoded-attribute bound, not the maximum complete SDP size.
4. Copy the substring after the prefix (`0x14296619E`); call `sub_140071700(..., 0)` for Base64-like decode at `0x142966294`. Missing decode-result presence follows the diagnostic `[Identity] Failed to base64-decode a=identity attribute`.
5. Parse decoded bytes into a JSON representation, reject invalid/nonobject results and follow the field checks below. Parser setup contains a numeric 256 parameter and custom parser state; its exact numeric nesting-limit meaning is not assumed solely from that value. The aggregate diagnostic explicitly mentions invalid JSON, nonobject payload, nesting limit and duplicate keys.

Failure leaves output presence byte `+0x80` zero. The representation has four string slots and a final presence byte; it is not a cryptographic verification result enum. [Key-check assembly](../Evidence/nethernet-expanded-scoped-identity-keys.md).

## Required envelope shape

The following keys and kinds are CONFIRMED by lookup instructions and type checks:

| Path | Required kind | Code |
| --- | --- | --- |
| Root | Object | Combined parse/object rejection near `0x142966A42`; object diagnostic at `0x15081ABE0` |
| `assertion` | String | Lookup/compare path near `0x142966ED7`; missing/type diagnostic at `0x1508F1DB8` |
| `idp` | Object | Literal address `aV2iIdp+4` resolves to `idp`, not `v2i_idp`; lookup `0x142966FC5`, object check `0x142966FF2` |
| `idp.domain` | String | Lookup `0x14296700F`; string-kind test at `0x142967039` |
| `idp.protocol` | String | Lookup `0x142967131`; string-kind test at `0x14296715B` |

This is a schema illustration using placeholders, not a valid signed game assertion:

```json
{
  "assertion": "<provider-produced opaque assertion>",
  "idp": {
    "domain": "<provider domain string>",
    "protocol": "<provider protocol string>"
  }
}
```

This parser establishes string types. It does not by those checks establish an allowed domain, the literal `default`, a token audience, signature algorithm or successful identity-provider verification. The parser can accept empty strings at the type-check level unless a later callback rejects them; no nonempty or trusted-domain policy is inferred here.

## Fingerprint document

CONFIRMED `sub_142965480`: it builds objects with `algorithm` at `0x14296556D` and `digest` at `0x142965599`, appends each to an array at `0x1429655B9`, puts that array under singular key `fingerprint` at `0x1429655E7`, then calls `sub_142967BE0` to produce string output (`0x142965602`). [Full pseudocode](../Evidence/nethernet-expanded-function-142965480.md).

```json
{
  "fingerprint": [
    {"algorithm": "<algorithm parsed from SDP>", "digest": "<digest parsed from SDP>"}
  ]
}
```

The empty result is compared against the exact **18-byte** document `{"fingerprint":[]}`. [Raw SIMD constants](../Evidence/nethernet-expanded-identity-channel-constants.md) at `0x1503B2CB0` / `0x1503B2CC0` resolve that text directly. Both local and remote paths use this comparison; it is not a guessed fingerprint format.

- Local `sub_142964CD0` logs `Local SDP has no a=fingerprint lines; skipping identity assertion` and leaves optional result absent for the empty document.
- Remote `sub_142965E70` calls the same fingerprint builder at `0x142966B01`, compares empty text at `0x142966B4B`, then logs `Remote SDP has no a=fingerprint lines; rejecting identity assertion` and leaves result absent.

The `algorithm`/`digest` strings come from SDP parsing; this observation does not prove they must equal SHA-256 and a particular colon-delimited digest length. Exact allowed fingerprint algorithms and canonicalization need the parser/provider checks, not just the historical example.

## Local identity provider boundary

`sub_142964CD0` invokes SDP interface slot `+0x60` at `0x142964D33` to serialize local SDP; failure logs a local serialization error. It derives the fingerprint document, then invokes identity-provider slot `+8` with that document at `0x142964DAC`. If that callback's optional result is absent, local result is absent. Provider slots `+0x10` and `+0x18` supply two additional string-like values at `0x142964E35` and `0x142964FFA`.

It returns four strings at output `+0/+0x20/+0x40/+0x60` and presence byte `+0x80` one at `0x142965236`. The strings consist of the provider's opaque assertion result, the two provider-supplied values and the derived fingerprint document. Mapping the two provider methods to exact domain/protocol semantics is strongly suggested by the remote symmetric representation, but requires concrete provider construction to confirm. Do not replace those virtual targets with an invented ES384 implementation.

## Remote result layout

CONFIRMED stores at `0x142966BD4`, `0x142966BFE`, `0x142966C28`, `0x142966C52`, `0x142966C6D`:

| Output offset | Stored representation |
| --- | --- |
| `+0x00` | `assertion` string copied from envelope |
| `+0x20` | `idp.domain` string |
| `+0x40` | `idp.protocol` string |
| `+0x60` | Locally derived JSON string for remote SDP fingerprints |
| `+0x80` | Presence byte, `1` only after this path's parsing and nonempty-fingerprint checks |

Each string is 32 bytes in the observed representation, with length/capacity at string-relative `+0x10/+0x18` and inline capacity 15. The full result allocation size beyond the final byte and any padding is not inferred.

## Direct distinction between parsing and trust

This pass confirms the envelope, field types, output structure and link to SDP fingerprints. It has not connected the concrete identity-provider implementation to the historical `assertion.fingerprints`, `token`, ES384 raw `R||S`, P-384 key handling, token issuer/audience checks, remote identity comparison or removal of the identity line before WebRTC's `setRemoteDescription`. Those remain separate targets. A nonzero parse-result presence byte must not be treated as an authenticated player identity.

See [nethernet.md](nethernet.md) for the audited historical-claim matrix, [Internals.md](Internals.md) for identifier formatting, and [Connection.md](Connection.md) for session callbacks. No live credential exchange, signature validation test or remote handshake was performed.

## Inputs that must remain separate

| Representation | Established source/use | Trust implication |
| --- | --- | --- |
| Tagged network identifier | Process-memory discriminator and formatting in `sub_14296A6A0` | Formatting/copying does not authenticate its owner |
| SDP envelope `idp` strings | Parsed remote `domain` and `protocol` fields | Type-correct strings are not an allowlist decision |
| SDP fingerprint JSON | Derived from the SDP using `sub_142965480` | Describes fingerprints; provider must bind/verify them |
| LAN 64-bit identifiers | Packed fields at `+4/+0x14` in discovery/signaling records | Shared application-derived LAN protection does not establish an account identity |
| Login authentication request | Independent [Login reader/request chain](../Login/Login.md) | Final cryptographic policy and relationship to SDP verification remain unresolved |

The [resumed survey](../Evidence/nethernet-resumed-survey.md) and [artifact checks](../Evidence/nethernet-expansion-checks.md) identify this database and verify saved capture completeness. The four-string parser result and its `+0x80` presence flag are the concrete implementation boundary available here; replacing that flag with a boolean named `authenticated` would overstate the evidence.
