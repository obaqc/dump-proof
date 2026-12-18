# Minecraft Protocol Reverse Engineering

## Scope
Evidence-based analysis of the currently opened Minecraft binary using IDA.

## Documentation
- [Architecture](Architecture.md)
- [Packets](Packets/)
- [NetherNet](NetherNet/)
- [Login Skin Data](Login/SkinData.md)
- [Functions](Functions/)
- [Structures](Structures/)

## Evidence labels
- CONFIRMED: directly supported by binary evidence.
- INFERRED: supported interpretation, not yet fully proven.
- UNKNOWN: unresolved.

## Progress
Not yet audited.

## Next steps
1. Identify packet registration and dispatch.
2. Trace serialization and deserialization.
3. Investigate login and SkinData.
4. Trace NetherNet transport and sessions.
5. Build the architecture map.
