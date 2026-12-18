# Skin JSON construction

## Scope and evidence

CONFIRMED: `sub_140E07AC0` constructs skin properties in a JSON value. This is the skin portion of the larger login JSON builder, not an independently established binary `LoginSkinData` layout. The literal key is `SkinId`; `SkinID` is not the spelling used here. The original C++ class name and public member types remain UNKNOWN.

Database: `C:\Users\knife\Downloads\Windows Client 26.70\Windows Client 26.70.i64`, session `ab1c78d6`, AMD64. VA `0x140E07AC0`, provisional RVA `0xE07AC0` (base `0x140000000`). [Pseudocode and strings](../Evidence/skin-json.md), [complete assembly](../Evidence/full-assembly-140e07ac0.md), [incoming xrefs](../Evidence/skin-xrefs.md). Callers include `sub_140E16830` at `0x140E1694A` and `sub_142AC3ED0` at `0x142AC3FE4`.

Recovered IDA prototype; integer and pointer types are decompiler approximations:

```cpp
__int64 __fastcall sub_140E07AC0(__int64 a1, _QWORD *a2);
```

`a1` is the destination JSON value; `a2` provides skin inputs. The return expression is a temporary-value destructor result, not an established success boolean. In the descriptions below, `nested = *(_QWORD *)a2[4]`. These are process-memory offsets, never packet offsets.

## Confirmed fields

Every row is CONFIRMED for this builder. Examples illustrate representation; they are not captured user data, defaults or known accepted values. Addresses identify the property lookup in `sub_140E07AC0`; the preceding constructor determines its JSON type. JSON object insertion order does not specify wire order or canonical signing order.

| Field | Type | Example | Description | Evidence |
| --- | --- | --- | --- | --- |
| `SkinId` | string | `<skin-id>` | Copied through pointer `a2[0]` | `0x140E07AF0`, key `0x140E07B00` |
| `SkinData` | Base64 string | `AQID` | Bytes from skin image `a2[1]`, pointer `+0x20`, count `+0x28` | encoder `0x140E07B2F`, key `0x140E07B4C` |
| `SkinImageWidth` | unsigned JSON number | `64` | Unsigned 32-bit load from skin image `+4`; allowed sizes unresolved here | `0x140E07BB3`, `0x140E07BC3` |
| `SkinImageHeight` | unsigned JSON number | `64` | Unsigned 32-bit load from skin image `+8` | `0x140E07BEB`, `0x140E07BFB` |
| `CapeData` | Base64 string | `<base64-cape-bytes>` | Bytes from cape image `a2[3]`, pointer `+0x20`, count `+0x28` | `0x140E07C26`, `0x140E07C43` |
| `CapeImageWidth` | unsigned JSON number | `<width>` | Cape image `+4` | `0x140E07CAA`, key `0x140E07CBA`; [literal bytes](../Evidence/login-vtable-bytes.md) at `0x1508A03F4` |
| `CapeImageHeight` | unsigned JSON number | `<height>` | Cape image `+8` | `0x140E07CE2`, key `0x140E07CF2`; literal `0x150814082` |
| `SkinResourcePatch` | Base64 string | `<base64-resource-patch>` | Encodes the string-like storage at `nested+0x40` | `0x140E07D2D`, key `0x140E07D4A`; literal `0x1508A2D7F` |
| `SkinGeometryData` | Base64 string | `<base64-geometry>` | Encodes output of `sub_1400036A0(nested+248, ...)` | `0x140E07DB5`, `0x140E07DD3`, key `0x140E07DF1` |
| `SkinGeometryDataEngineVersion` | Base64 string | `<base64-version-text>` | Encodes output of `sub_140FE6960(nested+264, ...)` | `0x140E07EB3`, `0x140E07ED1`, key `0x140E07EEF` |
| `SkinAnimationData` | Base64 string | `<base64-animation-text>` | Encodes string-like storage at `nested+312` | `0x140E07FD0`, key `0x140E07FED` |
| `AnimatedImageData` | array of objects | `[]` | Initialized before iterating records from `nested+224` to `nested+232`; stride 64 bytes | `0x140E08063`, loop `0x140E080B2`, append `0x140E0824C` |
| `ArmSize` | string | `<arm-size>` | Output of `sub_143556290`; enum mapping not yet established | `0x140E08280`, key `0x140E082A1` |
| `SkinColor` | string | `<color-text>` | Output of `sub_140B9AE60(nested+472, ...)`; exact color spelling unresolved | `0x140E08310`, key `0x140E0832D` |
| `PersonaPieces` | array of objects | `[]` | Records between `nested+376` and `nested+384`, stride 96 bytes | `0x140E083A2`, `0x140E083E9`, append `0x140E085AE` |
| `PieceTintColors` | array of objects | `[]` | Walks linked nodes rooted at `nested+416` | `0x140E085E0`, `0x140E08608`, append `0x140E08767` |
| `TrustedSkin` | boolean | `false` | Computed as byte at `nested+488 == 2`; not a direct boolean load | `0x140E0878C`, key `0x140E087A7` |
| `PremiumSkin` | boolean | `false` | Byte at `nested+489` passed to boolean constructor | `0x140E087D6`, key `0x140E087E6` |
| `PersonaSkin` | boolean | `false` | Byte at `nested+490` | `0x140E08811`, key `0x140E08821` |
| `OverrideSkin` | boolean | `false` | Byte at `nested+493` | `0x140E0884C`, key `0x140E0885C` |
| `CapeOnClassicSkin` | boolean | `false` | Byte at `nested+491` | `0x140E08887`, key `0x140E08897`; [literal bytes](../Evidence/skin-keys-and-alphabet.md) at `0x15087F12D` |
| `CapeId` | string | `<cape-id>` | Copied through `a2[2]` | `0x140E088B8`, key `0x140E088C8` |
| `ProfileHash` | string | `<profile-hash>` | Copies string-like member `nested+496`; hash algorithm unknown | `0x140E088F1`, key `0x140E08901` |

The otherwise unrendered geometry, version, animation and array key bytes are captured in [skin-keys-and-alphabet.md](../Evidence/skin-keys-and-alphabet.md). No RGBA format, dimension-to-byte-count formula or geometry JSON schema is inferred from the Base64 call alone.

## Animated images

All fields below are CONFIRMED in the same builder and occur once per animation object.

| Field | Type | Example | Description | Evidence |
| --- | --- | --- | --- | --- |
| `Type` | unsigned JSON number | `<type>` | Record `+0`; meanings pending | `0x140E080CF`, key `0x140E080DF` |
| `Image` | Base64 string | `<base64-image>` | Record byte pointer `+40`, count `+48` | `0x140E08106`, key `0x140E08122` |
| `ImageWidth` | unsigned JSON number | `<width>` | Record `+12` | `0x140E08180`, key `0x140E08190` |
| `ImageHeight` | unsigned JSON number | `<height>` | Record `+16` | `0x140E081AF`, key `0x140E081BF` |
| `Frames` | JSON number constructed from double | `1.0` | Reads a 32-bit float at record `+0x38`, converts it to double, then constructs the JSON number | `movss` at `0x140E081D8`, `cvtss2sd` at `0x140E081DD`, constructor `0x140E081E4`, key `0x140E081F4`; [constructor](../Evidence/function-1400014e0.md) |
| `AnimationExpression` | unsigned JSON number | `<expression>` | Record `+4`; enum meanings pending | `0x140E08213`, key `0x140E0821F` |

## Persona pieces and tint colors

| Field | Type | Example | Description | Evidence |
| --- | --- | --- | --- | --- |
| `PersonaPieces[].PackId` | string | `<formatted-pack-id>` | Hexadecimal, hyphenated formatting of record `+40/+48` | format literal and call `0x140E08447` / `0x140E0845E`, key `0x140E0847A` |
| `PersonaPieces[].PieceId` | string | `<piece-id>` | Record `+0` | `0x140E084D9`, key `0x140E084E9` |
| `PersonaPieces[].IsDefault` | boolean | `false` | Byte at record `+56` | `0x140E0850A`, key `0x140E0851A` |
| `PersonaPieces[].PieceType` | string | `<piece-type>` | `sub_143557770(record+32 enum, 0)` | `0x140E08539`, key `0x140E08555` |
| `PersonaPieces[].ProductId` | string | `<product-id>` | Record `+64` | `0x140E08575`, key `0x140E08581` |
| `PieceTintColors[].PieceType` | string | `<piece-type>` | `sub_143557770(node+16 enum, 0)` | `0x140E0864D`, key `0x140E08669` |
| `PieceTintColors[].Colors` | array of four strings | `["<c0>","<c1>","<c2>","<c3>"]` | Four conversions at node offsets 20, 36, 52, 68 | loop `0x140E086AD`, conversion `0x140E086EF`, append `0x140E08707` |

These are CONFIRMED construction operations. Accepted ID namespaces, enum strings and color grammar remain UNKNOWN.

## Base64 and value types

CONFIRMED: `sub_141DC6360` (VA `0x141DC6360`, provisional RVA `0x1DC6360`) uses the standard alphabet `ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789+/`, initialized by `sub_141DCAFE0` at `0x141DCB059`. The final partial group is padded with `=` when the fourth argument is enabled; the skin builder passes byte `1`. Evidence: [encoder](../Evidence/skin-byte-encoder.md), [actual initializer](../Evidence/function-141dcafe0.md), padding assignment `0x141DC6750`. This alphabet differs from Base64url used in some token formats; no token encoding is established by this helper.

The historical file [base64-alphabet-init.md](../Evidence/base64-alphabet-init.md) contains the destructor `sub_141DC62D0`, despite its original heading. The actual initializer is the separate capture above.

JSON constructors are independently captured: [string](../Evidence/json-string-constructor.md) `sub_140001560`, [unsigned](../Evidence/json-unsigned-constructor.md) `sub_1400014A0`, [boolean](../Evidence/function-1400015f0.md) `sub_1400015F0`, [double](../Evidence/function-1400014e0.md) `sub_1400014E0`. A constructor's numeric tag is a local JSON representation tag, not a packet field tag.

## JavaScript construction example

Illustrative Node.js construction of the confirmed JSON shape. Inputs are placeholders supplied by a caller. This does not construct a signed token, complete Login packet or valid skin; acceptance depends on validation and source data still under investigation. `Buffer.toString("base64")` matches the observed alphabet and padding.

```js
function buildSkinJson(input) {
  const b64 = bytes => Buffer.from(bytes).toString("base64");
  return {
    SkinId: input.skinId,
    SkinData: b64(input.skinBytes),
    SkinImageWidth: input.skinWidth,
    SkinImageHeight: input.skinHeight,
    CapeData: b64(input.capeBytes),
    CapeImageWidth: input.capeWidth,
    CapeImageHeight: input.capeHeight,
    SkinResourcePatch: b64(input.resourcePatchBytes),
    SkinGeometryData: b64(input.geometryTextBytes),
    SkinGeometryDataEngineVersion: b64(input.geometryVersionTextBytes),
    SkinAnimationData: b64(input.animationTextBytes),
    AnimatedImageData: input.animations.map(animation => ({
      Type: animation.type,
      Image: b64(animation.bytes),
      ImageWidth: animation.width,
      ImageHeight: animation.height,
      Frames: animation.frames,
      AnimationExpression: animation.expression,
    })),
    ArmSize: input.armSize,
    SkinColor: input.skinColor,
    PersonaPieces: input.personaPieces.map(piece => ({
      PackId: piece.packId, PieceId: piece.pieceId,
      IsDefault: piece.isDefault, PieceType: piece.pieceType,
      ProductId: piece.productId,
    })),
    PieceTintColors: input.tintColors.map(tint => ({
      PieceType: tint.pieceType, Colors: tint.colors, // four strings
    })),
    TrustedSkin: input.trustedSkin,
    PremiumSkin: input.premiumSkin,
    PersonaSkin: input.personaSkin,
    OverrideSkin: input.overrideSkin,
    CapeOnClassicSkin: input.capeOnClassicSkin,
    CapeId: input.capeId,
    ProfileHash: input.profileHash,
  };
}
// Supply actual IDs, image bytes, dimensions and enum values from verified inputs.
```

## Validation and unresolved work

CONFIRMED in [request validation pseudocode](../Evidence/function-140e09690.md) and [assembly](../Evidence/full-assembly-140e09690.md): `sub_140E09690` requires request state byte `+136 == 1`, obtains `SkinData`/dimensions and `CapeData`/dimensions, and invokes `sub_143564FF0` with each triple. It rejects an `AnimatedImageData` size over `999` at `0x140E09ECE`; checks each animation image; rejects `Type` outside `1..3` or `AnimationExpression` above `1` at `0x140E0A12D`. Numeric meanings and helper coercions require further tracing. This is a client-binary validation path, not proof of live server enforcement.

CONFIRMED correction: the validator's key is `PersonaPieces`. At `0x140E0A174`–`0x140E0A18C`, overlapping eight-byte stores of `0x50616E6F73726550` at offset zero and `0x736563656950616E` at offset five construct those 13 bytes. The decompiler's `strcpy(..., "PersonaPiece")` rendering omits the final `s`; the stored bytes and explicit length resolve the ambiguity. The lookup call is `sub_140E076A0` at `0x140E0A19B`. [Complete validator assembly](../Evidence/full-assembly-140e09690.md), [lookup helper](../Evidence/function-140e076a0.md), [incoming xrefs](../Evidence/login-pass-xrefs.md).

The validator also scans strings with quote, escape and comment handling and rejects nesting over `64`; source-field mapping is not yet complete. This scan does not by itself prove which comments the downstream parser accepts.

## Image validation helper

CONFIRMED: `sub_143564FF0` (VA `0x143564FF0`, provisional RVA `0x3564FF0`) is called for skin, cape and animation image triples from `sub_140E09690` at `0x140E09BD3`, `0x140E09C8D` and `0x140E09F6E`. The pseudocode's cape call marker is `0x140E09C93`; the incoming xref identifies the call instruction at `0x140E09C8D`. [Pseudocode](../Evidence/function-143564ff0.md), [complete assembly](../Evidence/assembly-143564ff0.md), [xrefs](../Evidence/login-pass-xrefs.md).

Recovered prototype, retaining IDA's approximate pointer representations:

```cpp
__int64 __fastcall sub_143564FF0(__int64 a1, unsigned __int64 a2,
                               __int64 a3, unsigned int a4);
```

Here `a1` is the image JSON value, `a2`/`a3` refer to width/height JSON values, and the low byte of `a4` controls the all-empty case. All three observed callers set that byte to 1. The helper returns its predicate in the low byte; IDA's integer return type is not a recovered source enum.

| Check | Observed constraint | Evidence |
| --- | --- | --- |
| Dimension types | Accept unsigned JSON integer tag 2, or signed integer tag 1 when nonnegative; other types fail | `0x143565029`–`0x1435650AC`; [tag accessor](../Evidence/function-140001a00.md), [constructors](../Evidence/function-1400014b0.md) |
| Image type | Require JSON string; predicate tests tag 4 | `0x1435650B9`–`0x1435650BE`; [predicate](../Evidence/function-140003690.md) |
| Encoded string size | Multiple of four and at most `0xA00000` bytes (10 MiB) | `0x14356512B`–`0x14356513F` |
| Decode / re-encode | Decode through `sub_141DC6820`; re-encode through padded standard Base64 and require byte-for-byte equality | decode `0x143565153`, encode `0x143565182`, size/memory comparisons `0x1435651B8`–`0x1435651BF` |
| Decoded cap | At most `0x4000000` bytes (64 MiB) | `0x14356515D`–`0x143565164`; encoded cap may already impose a tighter limit |
| Nonempty image | Both dimensions nonzero, each at most 4096, decoded byte count exactly `width * height * 4` | bound branch near `0x1435651E8`; multiply/shift/compare at `0x1435652E3`–`0x1435652EE` |
| Empty image | With the observed caller flag, width, height and decoded size must all be zero | `0x1435652D2`–`0x1435652DB` |

The four-byte-per-pixel size relationship is established; channel ordering, color space and image-content validity are UNKNOWN. Base64 equality establishes the accepted textual representation in this helper without assuming the decoder's behavior on every malformed input. These checks do not establish additional accepted-size restrictions elsewhere or live server enforcement.

UNKNOWN: additional dimension restrictions elsewhere and pixel channel order, geometry/resource schemas, trust-state enum meanings and provenance, profile-hash algorithm, enum spellings, defaults supplied upstream, token signing and verification policy, server-side skin handling. Device/platform and identity JSON fields belong to the surrounding builder and are documented in [Login.md](Login.md).
