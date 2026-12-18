# CraftingDataPacket

## Evidence and identity

Database: `Windows Client 26.70.i64`. Historical registry capture: `../ida-dump/registrars-*.json` (session `a3b56f89`); exact entry bytes re-read in session `ab1c78d6`. RVA arithmetic uses base `0x140000000`; see [ledger](../Evidence/Index.md).

| Property | Finding | Confidence / evidence |
| --- | --- | --- |
| Name | CraftingDataPacket | CONFIRMED in archived registrar strings |
| Registry ID | 52 (`0x34`) | CONFIRMED in archived `[cereal:packet]` registration at `0x1489a6820` |
| Metadata constant | `0x79307333` | CONFIRMED constant; meaning and wire role UNKNOWN |
| Registrar | `sub_1489A6820` | VA `0x1489a6820`; RVA `0x89A6820` |
| Direction / connection state | UNKNOWN | Must trace send sites and dispatcher; class name is insufficient |
| Wire ID / framing | UNKNOWN in this investigation | Registry value alone does not prove wire encoding |

## Description stored in the binary

> Sent from the server on level startup to send all recipes to the client.

CONFIRMED text in the archived registrar extraction at `0x1489a6820`. Descriptive metadata is not an observed handler implementation.

## Related functions and cross-references

| Relationship | Function / address | Evidence |
| --- | --- | --- |
| Name-string reference candidate | `sub_1489A5D00` | `../ida-packets.tsv`, string `0x1508187dd`; getter role requires individual inspection |
| Outgoing call from registrar | `sub_1489A8030` / `0x1489a8030` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_148AB74C0` / `0x148ab74c0` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_148AB7890` / `0x148ab7890` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_141EE2C40` / `0x141ee2c40` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_14605B400` / `0x14605b400` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_1489AF220` / `0x1489af220` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_148AB86B0` / `0x148ab86b0` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |

## Field inventory

The following are **observed reflection strings**, including nested type names and enum labels. They are not an exact field sequence. No C++ member offsets or wire types are inferred from these labels. Reflection helper: `sub_1489a8030`.

| Observed label | String address | Wire type / order |
| --- | --- | --- |
| ShapedRecipePayload | `0x15090750e` | UNKNOWN |
| Recipe Id | `0x15090bd1b` | UNKNOWN |
| Width | `0x1508a04b9` | UNKNOWN |
| Height | `UNKNOWN` | UNKNOWN |
| Ingredients | `0x150820902` | UNKNOWN |
| Results | `UNKNOWN` | UNKNOWN |
| UUID | `0x150b1f9b4` | UNKNOWN |
| Tag | `UNKNOWN` | UNKNOWN |
| Priority | `0x1507e5318` | UNKNOWN |
| Assume Symmetry | `0x1507e739d` | UNKNOWN |
| Unlocking Requirement | `0x15080e40c` | UNKNOWN |
| Net Id | `UNKNOWN` | UNKNOWN |
| ShapelessRecipePayload | `0x1509074ab` | UNKNOWN |
| MultiRecipePayload | `0x1509074fb` | UNKNOWN |
| Multi-Recipe UUID | `0x150b1f99a` | UNKNOWN |
| SmithingTransformRecipePayload | `0x1509074c2` | UNKNOWN |
| Template Ingredient | `0x15080f038` | UNKNOWN |
| Base Ingredient | `0x15080f04c` | UNKNOWN |
| Addition Ingredient | `0x15080f024` | UNKNOWN |
| Result | `0x15081091e` | UNKNOWN |
| SmithingTrimRecipePayload | `0x1509074e1` | UNKNOWN |
| PotionMixDataEntry | `0x1507e70e1` | UNKNOWN |
| From Potion Id | `0x15090bc2c` | UNKNOWN |
| Reagent Item Id | `0x15090bc94` | UNKNOWN |
| Reagent Item Aux | `0x1507f0ca8` | UNKNOWN |
| To Potion Id | `0x15090bc1f` | UNKNOWN |
| To Item Aux | `0x1507f0cb9` | UNKNOWN |
| ContainerMixDataEntry | `0x1507e70cb` | UNKNOWN |
| To Item Id | `0x15090bca4` | UNKNOWN |
| MaterialReducerEntryOutput | `0x1507f8ca6` | UNKNOWN |
| Item Id | `0x15090bcb4` | UNKNOWN |
| Item Count | `0x150807eda` | UNKNOWN |
| MaterialReducerDataEntry | `0x1507e70f4` | UNKNOWN |
| From Item Key | `0x1507ed286` | UNKNOWN |
| Item Ids and Counts | `0x15081f393` | UNKNOWN |
| CraftingDataPacketPayload | `0x15090605a` | UNKNOWN |
| Shapeless Recipes | `0x1508375c8` | UNKNOWN |
| Multi Recipes | `0x150837619` | UNKNOWN |
| Shapeless Chemistry Recipes | `0x150837589` | UNKNOWN |
| Shaped Chemistry Recipes | `0x1508375a5` | UNKNOWN |
| Smithing Transform Recipes | `0x1508375e8` | UNKNOWN |
| Smithing Trim Recipes | `0x150837603` | UNKNOWN |
| Potion Mixes | `0x1508344d2` | UNKNOWN |
| Container Mixes | `0x1508344c2` | UNKNOWN |
| Material Reducers | `0x150828c90` | UNKNOWN |
| Clear Recipes | `0x1508375da` | UNKNOWN |

## Serialization, deserialization and handling

| Requested detail | Status |
| --- | --- |
| Exact field order and byte encoding | UNKNOWN; no verified wire implementation attached to this record |
| Conditional / optional fields | UNKNOWN; reflection string presence is insufficient |
| Defaults and validation | UNKNOWN; requires constructors and reader branches |
| Packet dispatch and server-side handling | UNKNOWN; no handler assigned merely from registrar references |
| Example packet structure | No wire example yet; the field inventory above is research metadata only |
| C/C++ signature, parameter types, calling convention | UNKNOWN until individually decompiled; `sub_` label is the original IDA name |

## Exact byte pattern

AMD64 function-entry bytes captured from IDA. This is a code-search pattern, not a packet signature on the network. No uniqueness or cross-build stability is claimed.

```text
56 48 81 EC A0 0 0 0 48 89 CE E8 0 18 0 0 48 8D 4E 18 E8 87 C 11 0 81 78 60 70 58 C2 D4
```

Mask: `xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx` (32 fixed bytes, no wildcard). A different build or link layout may change relative operands. [Raw byte capture](../Evidence/registrar-entry-bytes.md).

## Investigation still required

Follow the name getter to the containing vtable; resolve reader, writer and dispatch entries using actual call sites. Inspect each stream primitive before documenting widths, signedness or order. Inspect server paths only if present in this client binary.
