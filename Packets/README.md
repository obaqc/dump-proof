# Bedrock 26.70 Packet Catalog (Windows, Minecraft.Windows.exe)

## Audit correction — 2026-12-17

The historical catalog below is preserved. Its `fn` / `payloadWriteFn` columns identify **reflection registration candidates**, not proven wire writers. The introductory claim that every ID is a wire VarUInt and the description of each hash as a schema fingerprint have not been established by the captures. Treat those claims as UNKNOWN until a wire writer or reader is traced. `[cereal:packet]` values are confirmed registry metadata; their use on the wire requires separate evidence.

Live example: `sub_145224D60` registers `LoginPacket`, metadata value `1`, and constant `0x54D1AC8A`; it calls `sub_145226880` for reflection registration. This is visible at `0x145224D9C`, `0x145224DDB`, `0x145224DF8` and `0x145224E24`. It does not write login bytes in that path. See [registry analysis](../Serialization/Index.md) and [evidence](../Evidence/Index.md).

The historical CSV also assigns `sub_140E16830` as Login's `payloadWriteFn`. That function needs independent investigation; its name in a CSV is not evidence of packet serialization. Per-packet pages distinguish registry evidence from unresolved wire behavior.

Auto-generated from `master-catalog.csv` (IDA session `a3b56f89`). **244** catalogued ids, **239** with a name, **178** with a located payload serializer. The id column is the client internal numeric packet id and equals the VarUInt id written on the wire (see `../Architecture.md`). id == the `[cereal:packet]` value registered in the binary (directly confirmed for ids 1-4).

## Columns
- `id` - wire VarUInt packet id.
- `hash` - 32-bit per-packet structure hash (schema fingerprint). Wire role INFERRED (validation/metadata).
- `name` - registered packet name string (pool 0x150816EF3..0x15081882B).
- `payload` - payload type name if known.
- `fn` - payload serializer function address (cereal serialize).

## Full catalog

| id | hash | name | payload | fn |
| --: | ---- | ---- | ---- | ---- |
| 1 | 54D1AC8A | LoginPacket |  |  |
| 2 | 757515E1 | PlayStatusPacket | PlayStatusPacketPayload | sub_143AB85D0 |
| 3 | 326B6615 | ServerToClientHandshakePacket | ServerToClientHandshakePacketPayload | sub_141EF3110 |
| 4 | 319D3AAD | ClientToServerHandshakePacket | ClientToServerHandshakePacketPayload | sub_146F15C40 |
| 5 | 66F35E47 | *5 (unnamed) |  |  |
| 6 | B812CCFD | ResourcePacksInfoPacket |  |  |
| 7 | 18665F0 | ResourcePackStackPacket |  |  |
| 8 | 4A57D794 | ResourcePackClientResponsePacket |  | sub_146C8BE60 |
| 9 | E60EFFB6 | TextPacket |  | sub_146072570 |
| 10 | 34EC2782 | SetTimePacket | SetTimePacketPayload | sub_146AD21F0 |
| 11 | CE98D481 | StartGamePacket |  | sub_146AF70E0 |
| 12 | BDB0B035 | AddPlayerPacket |  | sub_144580500 |
| 13 | D3535569 | AddActorPacket |  | sub_144570A40 |
| 14 | D25DF28A | RemoveActorPacket | RemoveActorPacketPayload | sub_146C70370 |
| 15 | 770F458 | AddItemActorPacket |  |  |
| 16 | 0B1EC9EB | ServerPlayerPostMovePositionPacket | ServerPlayerPostMovePositionPacketPayload | sub_141EE4340 |
| 17 | 88C530F2 | TakeItemActorPacket | TakeItemActorPacketPayload | sub_14606FF40 |
| 18 | 53A667BC | MoveActorAbsolutePacket |  |  |
| 19 | 1307E655 | MovePlayerPacket |  | sub_1452520A0 |
| 21 | CC337DC9 | UpdateBlockPacket |  | sub_14609F880 |
| 22 | AB3AAA08 | AddPaintingPacket |  |  |
| 25 | 15BEF003 | LevelEventPacket |  | sub_145219B10 |
| 26 | 9548A3B6 | BlockEventPacket |  | sub_1445DA040 |
| 27 | 661DA7BE | ActorEventPacket |  | sub_14456AC80 |
| 28 | 9022EB3C | MobEffectPacket |  | sub_145237C20 |
| 29 | F585D591 | UpdateAttributesPacket |  | sub_14609C670 |
| 30 | 7120821D | InventoryTransactionPacket |  |  |
| 31 | C27BD8B3 | MobEquipmentPacket |  | sub_14523D5C0 |
| 32 | 2D4CF03C | MobArmorEquipmentPacket |  | sub_145232230 |
| 33 | C7C81C4B | InteractPacket |  | sub_144388990 |
| 34 | 7B0EDA94 | BlockPickRequestPacket |  | sub_1445DC9E0 |
| 35 | D256278C | ActorPickRequestPacket | ActorPickRequestPacketPayload | sub_14456C2D0 |
| 36 | 689FF2E2 | PlayerActionPacket |  | sub_143ABF820 |
| 38 | 6B9874CB | HurtArmorPacket |  |  |
| 39 | 886222B8 | SetActorDataPacket |  | sub_141F217B0 |
| 40 | 85BDAD12 | SetActorMotionPacket |  | sub_141F27630 |
| 41 | A08D51D0 | SetActorLinkPacket |  |  |
| 42 | 4C515981 | SetHealthPacket | SetHealthPacketPayload | sub_146AAA8E0 |
| 43 | DE58B68D | SetSpawnPositionPacket |  | sub_146AD03B0 |
| 44 | B51A7848 | AnimatePacket |  | sub_1445954B0 |
| 45 | FD231C7B | RespawnPacket |  | sub_146CA58B0 |
| 46 | 6A0DF098 | ContainerOpenPacket |  | sub_148998ED0 |
| 47 | 16758AF4 | ContainerClosePacket |  |  |
| 48 | 64D8B584 | PlayerHotbarPacket |  |  |
| 49 | D0604D50 | InventoryContentPacket |  | sub_14438DB20 |
| 50 | EE14839F | InventorySlotPacket |  | sub_1443935D0 |
| 51 | E4243778 | ContainerSetDataPacket |  |  |
| 52 | 79307333 | CraftingDataPacket |  | sub_1489A8030 |
| 54 | 3C91EC82 | GuiDataPickItemPacket | GuiDataPickItemPacketPayload | sub_144380350 |
| 56 | 3E438917 | BlockActorDataPacket |  |  |
| 58 | 18BF6AE2 | LevelChunkPacket |  | sub_145212580 |
| 59 | 814DA10A | SetCommandsEnabledPacket | SetCommandsEnabledPacketPayload | sub_141F29120 |
| 60 | DF1353DA | SetDifficultyPacket |  | sub_141F30330 |
| 61 | A5E083C7 | ChangeDimensionPacket |  |  |
| 62 | CFBADB50 | SetPlayerGameTypePacket | SetPlayerGameTypePacketPayload | sub_146ABD780 |
| 63 | 24402070 | PlayerListPacket |  | sub_143AEB030 |
| 64 | 493BA739 | SimpleEventPacket | SimpleEventPacketPayload | sub_146AE7070 |
| 65 | 595ED9EB | LegacyTelemetryEventPacket |  |  |
| 66 | 6F70E99D | SpawnExperienceOrbPacket |  | sub_146AEEED0 |
| 67 | 2DD03EF3 | ClientboundMapItemDataPacket |  | sub_148955A60 |
| 68 | 1DDD3566 | MapInfoRequestPacket |  |  |
| 69 | 70512991 | RequestChunkRadiusPacket |  |  |
| 70 | E3E05B4B | ChunkRadiusUpdatedPacket | ChunkRadiusUpdatedPacketPayload | sub_146F00B50 |
| 72 | 5B571AB2 | GameRulesChangedPacket | GameRulesChangedPacketPayload | sub_144366BF0 |
| 73 | C1CA1106 | CameraPacket | CameraPacketPayload | sub_146EE6FD0 |
| 74 | D89A4BBC | BossEventPacket |  | sub_146ED7650 |
| 75 | 73AC7EC6 | ShowCreditsPacket |  | sub_146AE00D0 |
| 76 | 9D036AEE | AvailableCommandsPacket |  | sub_1445A3F10 |
| 77 | B924E5FB | CommandRequestPacket |  | sub_14898F2D0 |
| 78 | 8CAF810E | CommandBlockUpdatePacket |  | sub_148985FF0 |
| 79 | 1F05469F | CommandOutputPacket | CommandOutputPacketPayload | sub_14898B230 |
| 80 | 6EB30C0A | UpdateTradePacket |  |  |
| 81 | BD7CFA78 | UpdateEquipPacket |  |  |
| 82 | 4BD0A65C | ResourcePackDataInfoPacket |  |  |
| 83 | 75CA2C49 | ResourcePackChunkDataPacket |  |  |
| 84 | 8C9E8172 | ResourcePackChunkRequestPacket |  |  |
| 85 | 5F3144EE | TransferPacket |  |  |
| 86 | CD8B84DA | PlaySoundPacket |  | sub_143AB5DA0 |
| 87 | DBF3550C | StopSoundPacket |  |  |
| 88 | A119CB5F | SetTitlePacket |  | sub_146AD7760 |
| 89 | A786C0E2 | AddBehaviorTreePacket | AddBehaviorTreePacketPayload | sub_1445749B0 |
| 90 | E291A37A | StructureBlockUpdatePacket |  | sub_146B0CBF0 |
| 91 | EE682271 | ShowStoreOfferPacket |  | sub_146AE6530 |
| 92 | 0E0FA772 | PurchaseReceiptPacket |  | sub_146C6A2F0 |
| 93 | 4C2CD075 | PlayerSkinPacket |  | sub_143AF6BC0 |
| 94 | 9906D117 | *94 (unnamed) |  |  |
| 95 | C432BAF9 | AutomationClientConnectPacket |  |  |
| 96 | B40F051F | SetLastHurtByPacket | SetLastHurtByPacketPayload | sub_146AB0680 |
| 97 | 527B8594 | BookEditPacket |  | sub_1445DF4F0 |
| 98 | E14BD50D | NpcRequestPacket |  | sub_143A99AF0 |
| 99 | D3BD30B0 | PhotoTransferPacket |  | sub_143AB0450 |
| 100 | AF89F905 | ModalFormRequestPacket |  |  |
| 101 | 1C6C1B13 | ModalFormResponsePacket |  | sub_145244650 |
| 102 | CD4DDE50 | ServerSettingsRequestPacket | ServerSettingsRequestPacketPayload | sub_141EE9820 |
| 103 | A3A57F1C | ServerSettingsResponsePacket | ServerSettingsResponsePacketPayload | sub_141EEB6A0 |
| 104 | 8197E735 | ShowProfilePacket | ShowProfilePacketPayload | sub_146AE21B0 |
| 105 | 434C1FD6 | SetDefaultGameTypePacket |  |  |
| 106 | 48A78B08 | RemoveObjectivePacket | RemoveObjectivePacketPayload | sub_146C72650 |
| 107 | 15DC3E46 | SetDisplayObjectivePacket |  | sub_141F343F0 |
| 108 | BBCDB17B | SetScorePacket |  | sub_146AC4CE0 |
| 109 | AB1FE570 | LabTablePacket |  | sub_1451ED290 |
| 110 | E125457F | UpdateBlockSyncedPacket |  | sub_1460A3480 |
| 111 | 5D35AB75 | MoveActorDeltaPacket |  |  |
| 112 | C688749F | SetScoreboardIdentityPacket |  | sub_146ACC100 |
| 113 | C7A2EEB7 | SetLocalPlayerAsInitializedPacket | SetLocalPlayerAsInitializedPacketPayload | sub_146AB2B60 |
| 114 | 8186AFAD | UpdateSoftEnumPacket |  | sub_1460B44C0 |
| 115 | 8F2EDDEB | NetworkStackLatencyPacket |  |  |
| 118 | 90B1199B | SpawnParticleEffectPacket |  |  |
| 119 | FDEA4D5F | AvailableActorIdentifiersPacket |  |  |
| 121 | 432BC8A7 | NetworkChunkPublisherUpdatePacket |  | sub_143A873C0 |
| 122 | 3318E7B2 | BiomeDefinitionListPacket |  |  |
| 123 | E03DCD4C | LevelSoundEventPacket |  | sub_14521E0F0 |
| 124 | 9640CA50 | LevelEventGenericPacket |  |  |
| 125 | 6147CB6D | LecternUpdatePacket |  | sub_1451F1530 |
| 129 | F7636BEE | ClientCacheStatusPacket | ClientCacheStatusPacketPayload | sub_146F0ACD0 |
| 130 | C0208C33 | OnScreenTextureAnimationPacket |  |  |
| 131 | 2978BAF6 | MapCreateLockedCopyPacket | MapCreateLockedCopyPacketPayload | sub_145227E70 |
| 132 | 7D401D7D | StructureTemplateDataRequestPacket |  |  |
| 133 | A43CC91B | StructureTemplateDataResponsePacket |  |  |
| 135 | 4CE36145 | ClientCacheBlobStatusPacket |  | sub_146F04E50 |
| 136 | 95DB9CA7 | ClientCacheMissResponsePacket |  | sub_146F08B20 |
| 137 | 93BF92C0 | EducationSettingsPacket | EducationSettingsPacketPayload | sub_1443594F0 |
| 138 | D161280F | EmotePacket |  | sub_144361720 |
| 139 | 714B3FDE | MultiplayerSettingsPacket |  | sub_143A82BD0 |
| 140 | 7CE2C2BD | SettingsCommandPacket | SettingsCommandPacketPayload | sub_146ADC040 |
| 141 | 0B5F1088 | AnvilDamagePacket | AnvilDamagePacketPayload | sub_1445981D0 |
| 142 | 0CDBB8B9 | CompletedUsingItemPacket | CompletedUsingItemPacketPayload | sub_1489915B0 |
| 143 | DBBC3CB0 | NetworkSettingsPacket |  | sub_143A8B830 |
| 144 | 0C70702A | PlayerAuthInputPacket |  | sub_143AC7620 |
| 145 | 84AADD69 | CreativeContentPacket | CreativeContentPacketPayload | sub_1489B80C0 |
| 146 | 195600A5 | PlayerEnchantOptionsPacket |  | sub_143AE16F0 |
| 147 | C8363777 | ItemStackRequestPacket |  | sub_1443A1360 |
| 148 | E38BCF45 | ItemStackResponsePacket | ItemStackResponsePacketPayload | sub_1443A49F0 |
| 149 | F580650E | PlayerArmorDamagePacket |  | sub_143AC31C0 |
| 150 | 4D2721F | CodeBuilderPacket | CodeBuilderPacketPayload | sub_14897C620 |
| 151 | CE2AA317 | UpdatePlayerGameTypePacket |  | sub_1460B1520 |
| 152 | AACFA587 | EmoteListPacket |  | sub_14435E030 |
| 153 | 17FFE825 | PositionTrackingDBServerBroadcastPacket |  |  |
| 154 | 4627B433 | PositionTrackingDBClientRequestPacket |  |  |
| 155 | 1F3D38DC | DebugInfoPacket | DebugInfoPacketPayload | sub_144348A60 |
| 156 | 6EB6B998 | PacketViolationWarningPacket |  | sub_143AA4EA0 |
| 157 | F28FA2B8 | MotionPredictionHintsPacket |  | sub_1452487B0 |
| 158 | 4D687407 | AnimateEntityPacket |  | sub_144591250 |
| 159 | 740953C0 | CameraShakePacket |  | sub_146EED4D0 |
| 160 | 699ABD98 | PlayerFogPacket |  | sub_143AE4370 |
| 161 | 927AE8 | CorrectPlayerMovePredictionPacket |  |  |
| 162 | 1AB67331 | ItemRegistryPacket |  | sub_14439C320 |
| 164 | D0F9EC1A | ClientboundDebugRendererPacket |  |  |
| 165 | 1E455D2A | SyncActorPropertyPacket |  |  |
| 168 | 25D676E | SimulationTypePacket | SimulationTypePacketPayload | sub_146AEAA50 |
| 169 | 2A493F76 | NpcDialoguePacket |  | sub_143A93FE0 |
| 170 | 518E091B | EduUriResourcePacket | EduUriResourcePacketPayload | sub_144357020 |
| 171 | 80003737 | CreatePhotoPacket | CreatePhotoPacketPayload | sub_1489B4060 |
| 172 | 283AF1B9 | UpdateSubChunkBlocksPacket |  | sub_1460B8D70 |
| 174 | C5C7630A | SubChunkPacket |  | sub_14605A910 |
| 175 | 3C5EFAFB | SubChunkRequestPacket |  | sub_146062AD0 |
| 176 | DCF4D58E | PlayerStartItemCooldownPacket |  |  |
| 177 | 7C220FAD | ScriptMessagePacket | ScriptMessagePacketPayload | sub_146CA79D0 |
| 178 | 2A816B2E | CodeBuilderSourcePacket |  | sub_148980F00 |
| 179 | BBB1147C | TickingAreasLoadStatusPacket | TickingAreasLoadStatusPacketPayload | sub_1460820F0 |
| 180 | 37C35D87 | DimensionDataPacket |  | sub_14434D0C0 |
| 181 | F877283C | AgentActionEventPacket |  | sub_144586410 |
| 182 | 0AE85278 | ChangeMobPropertyPacket |  | sub_146EF6780 |
| 183 | E9F79DD2 | LessonProgressPacket |  | sub_14520E990 |
| 184 | E3CDD720 | RequestAbilityPacket |  |  |
| 185 | 20C4B49A | RequestPermissionsPacket |  | sub_146C81E20 |
| 186 | 29CBF44D | ToastRequestPacket | ToastRequestPacketPayload | sub_146084510 |
| 187 | 79958B9A | UpdateAbilitiesPacket | UpdateAbilitiesPacketPayload | sub_146094490 |
| 188 | 609F3621 | UpdateAdventureSettingsPacket |  |  |
| 189 | E8A7A999 | DeathInfoPacket |  | sub_1443475C0 |
| 190 | DC7AEF36 | EditorNetworkPacket |  |  |
| 191 | 994DA98E | FeatureRegistryPacket | FeatureRegistryPacketPayload | sub_144363CC0 |
| 192 | B8B72D5D | ServerStatsPacket | ServerStatsPacketPayload | sub_141EEDCC0 |
| 193 | E316CF79 | *193 (unnamed) |  |  |
| 194 | D3E8F354 | GameTestRequestPacket |  | sub_14436BA50 |
| 195 | 25CAB467 | GameTestResultsPacket | GameTestResultsPacketPayload | sub_14436E0E0 |
| 196 | 2A546E73 | UpdateClientInputLocksPacket | UpdateClientInputLocksPacketPayload | sub_1460A5930 |
| 198 | 5BEBD472 | CameraPresetsPacket | CameraPresetsPacketPayload | sub_146EE96A0 |
| 199 | B5487767 | UnlockedRecipesPacket |  | sub_146092460 |
| 300 | 5AFC8CFA | CameraInstructionPacket | CameraInstructionPacketPayload | sub_146EE49B0 |
| 302 | A17F5DA5 | TrimDataPacket | TrimDataPacketPayload | sub_14608C020 |
| 303 | 38AF940 | OpenSignPacket | OpenSignPacketPayload | sub_143AA02D0 |
| 304 | DFBB321C | AgentAnimationPacket |  | sub_14458CF90 |
| 305 | 94648A48 | RefreshEntitlementsPacket | RefreshEntitlementsPacketPayload | sub_146C6EBD0 |
| 306 | 9736FABA | PlayerToggleCrafterSlotRequestPacket |  | sub_146C495F0 |
| 307 | 29B7A270 | SetPlayerInventoryOptionsPacket | SetPlayerInventoryOptionsPacketPayload | sub_146AC01E0 |
| 308 | CCDCAEA0 | SetHudPacket |  | sub_146AAF1F0 |
| 309 | 5AE9B4F9 | AwardAchievementPacket | AwardAchievementPacketPayload | sub_1445A5F50 |
| 310 | 5F91AE5C | ClientboundCloseFormPacket | ClientboundCloseFormPacketPayload | sub_146F1E500 |
| 312 | 562635F2 | ServerboundLoadingScreenPacket |  | sub_141F0D590 |
| 313 | 972B4473 | JigsawStructureDataPacket |  | sub_1451E8F60 |
| 314 | 263B0F03 | CurrentStructureFeaturePacket | CurrentStructureFeaturePacketPayload | sub_1489BB350 |
| 315 | 23B8DA32 | ServerboundDiagnosticsPacket |  |  |
| 316 | 4E1FA1C0 | CameraAimAssistPacket |  | sub_146EDE200 |
| 317 | 7E5B5835 | ContainerRegistryCleanupPacket |  | sub_14899CA40 |
| 318 | 3FF35315 | MovementEffectPacket |  | sub_1452567A0 |
| 320 | 3B2741A4 | CameraAimAssistPresetsPacket |  |  |
| 321 | 86DF5B2D | *321 (unnamed) |  |  |
| 322 | 0E6C8369 | ClientMovementPredictionSyncPacket |  | sub_146F14230 |
| 323 | 73B8C3 | UpdateClientOptionsPacket |  |  |
| 324 | 37DCA677 | PlayerVideoCapturePacket |  |  |
| 325 | 1910948B | PlayerUpdateEntityOverridesPacket |  | sub_146C4CD90 |
| 326 | F4434B33 | PlayerLocationPacket |  | sub_143AF1DB0 |
| 327 | BE495AC8 | ClientboundControlSchemeSetPacket | ClientboundControlSchemeSetPacketPayload | sub_146F1FFD0 |
| 328 | E6249978 | PrimitiveShapesPacket |  |  |
| 329 | D8CD159D | ServerboundPackSettingChangePacket |  | sub_141F13F20 |
| 330 | 79D7B853 | ClientboundDataStorePacket |  |  |
| 331 | 848D4F3 | GraphicsOverrideParameterPacket |  |  |
| 332 | 160CC97F | ServerboundDataStorePacket |  |  |
| 333 | 69E915B3 | ClientboundDataDrivenUIShowScreenPacket |  |  |
| 334 | 6BC16A86 | ClientboundDataDrivenUICloseScreenPacket |  |  |
| 335 | 96CC2C67 | ClientboundDataDrivenUIReloadPacket |  |  |
| 336 | 1773D19F | ClientboundTextureShiftPacket |  | sub_148970CA0 |
| 337 |  | VoxelShapesPacket |  |  |
| 338 | 2F3978A3 | CameraSplinePacket |  |  |
| 339 | C26CA6E9 | CameraAimAssistActorPriorityPacket |  |  |
| 340 | 330ABE28 | ResourcePacksReadyForValidationPacket | ResourcePacksReadyForValidationPacketPayload | sub_146CA1800 |
| 341 | 5FDDB61A | LocatorBarPacket |  |  |
| 342 | F2CD6C41 | PartyChangedPacket | PartyChangedPacketPayload | sub_143AA7FC0 |
| 343 | AEC74DD4 | ServerboundDataDrivenScreenClosedPacket | ServerboundDataDrivenScreenClosedPacketPayload | sub_141EF9E30 |
| 344 | C260C8CD | SyncWorldClocksPacket |  | sub_14606C190 |
| 345 | CC1D0910 | ClientboundAttributeLayerSyncPacket |  | sub_146F18F20 |
| 346 | 701A3513 | ServerStoreInfoPacket | ServerStoreInfoPacketPayload | sub_141EF0B20 |
| 347 | 55C5330F | ServerPresenceInfoPacket | ServerPresenceInfoPacketPayload | sub_141EE71F0 |
| 348 | D8D6A00E | ClientboundUpdateSoundDataPacket |  | sub_148975C10 |
| 349 | DC841F61 | SendPartyDestinationCookiePacket |  | sub_141EE1240 |
| 350 | F5D49CCC | PartyDestinationCookieResponsePacket |  | sub_143AABDE0 |
| 351 | 6B83DABC | SetPlayerFurnaceOptionsPacket |  | sub_146ABBD80 |
| 352 | EEC42C7D | RecordStartedPacket | RecordStartedPacketPayload | sub_146C6C570 |
| 353 | D9B1A237 | ClientboundMatchmakingStatePacket |  | sub_14895BA30 |
| 354 | 97151AB6 | ServerboundStonecutterSetRecipePacket |  | sub_141F1EBA0 |
| 355 | 693C4F9A | ClientboundStonecutterSetRecipePacket |  | sub_14896CF30 |
| 356 | 0F425A8 | ServerboundMatchmakingCancelPacket | ServerboundMatchmakingCancelPacketPayload | sub_141F10150 |
| 357 | BC93D099 | SetPassengerOfBlockPacket |  |  |
| 358 | A6978819 | ServerboundCursorItemDragPacket |  | sub_141EF7C00 |
| 359 | 3239E467 | ClientboundPlayAudioContentPacket |  | sub_1489697A0 |
| 360 | DE7EFDD8 | ServerboundRegisterAudioContentPacket |  | sub_141F174C0 |
| 361 | 38EF8A07 | ChatPacket |  | sub_146EF7B90 |
| 362 | D812DE16 | ServerboundRequestOnlineMusicPlaybackPacket |  | sub_141F1B840 |
| 363 | 1AEDAC56 | ClientboundOnlineMusicPlaybackResponsePacket |  | sub_148965CF0 |
| 364 | 181CFB68 | PlayerToggleArmorVisibilityRequestPacket | PlayerToggleArmorVisibilityRequestPacketPayload | sub_146C453B0 |
| 365 | F8AC8746 | ClientboundMusicPlaybackFailurePacket |  | sub_148961BB0 |
| 366 |  | *366 (unnamed) |  |  |
| 367 | 6F215E55 | VirtualContainerClosePacket |  | sub_1460C30C0 |

## Unnamed ids (hash present, no name string)
5, 94, 193, 321, 366

## Named packets with no located payload serializer yet
1 LoginPacket   6 ResourcePacksInfoPacket   7 ResourcePackStackPacket   15 AddItemActorPacket   18 MoveActorAbsolutePacket   22 AddPaintingPacket   30 InventoryTransactionPacket   38 HurtArmorPacket   41 SetActorLinkPacket   47 ContainerClosePacket   48 PlayerHotbarPacket   51 ContainerSetDataPacket   56 BlockActorDataPacket   61 ChangeDimensionPacket   65 LegacyTelemetryEventPacket   68 MapInfoRequestPacket   69 RequestChunkRadiusPacket   80 UpdateTradePacket   81 UpdateEquipPacket   82 ResourcePackDataInfoPacket   83 ResourcePackChunkDataPacket   84 ResourcePackChunkRequestPacket   85 TransferPacket   87 StopSoundPacket   95 AutomationClientConnectPacket   100 ModalFormRequestPacket   105 SetDefaultGameTypePacket   111 MoveActorDeltaPacket   115 NetworkStackLatencyPacket   118 SpawnParticleEffectPacket   119 AvailableActorIdentifiersPacket   122 BiomeDefinitionListPacket   124 LevelEventGenericPacket   130 OnScreenTextureAnimationPacket   132 StructureTemplateDataRequestPacket   133 StructureTemplateDataResponsePacket   153 PositionTrackingDBServerBroadcastPacket   154 PositionTrackingDBClientRequestPacket   161 CorrectPlayerMovePredictionPacket   164 ClientboundDebugRendererPacket   165 SyncActorPropertyPacket   176 PlayerStartItemCooldownPacket   184 RequestAbilityPacket   188 UpdateAdventureSettingsPacket   190 EditorNetworkPacket   315 ServerboundDiagnosticsPacket   320 CameraAimAssistPresetsPacket   323 UpdateClientOptionsPacket   324 PlayerVideoCapturePacket   328 PrimitiveShapesPacket   330 ClientboundDataStorePacket   331 GraphicsOverrideParameterPacket   332 ServerboundDataStorePacket   333 ClientboundDataDrivenUIShowScreenPacket   334 ClientboundDataDrivenUICloseScreenPacket   335 ClientboundDataDrivenUIReloadPacket   337 VoxelShapesPacket   338 CameraSplinePacket   339 CameraAimAssistActorPriorityPacket   341 LocatorBarPacket   357 SetPassengerOfBlockPacket

## Descriptions (from binary [cereal:packet_details])

| id | name | description |
| --: | ---- | ---- |
| 2 | PlayStatusPacket | Used after the Server handles a Login or (Sub)Client Authentication Packet If everything is good, then it sends this packet to the client to finish the handshake. If everything is not good, it term... |
| 3 | ServerToClientHandshakePacket | Sent from the server at the end of the login packet |
| 6 | ResourcePacksInfoPacket | Sends resource pack information to the client including pack IDs, versions, sizes, and content keys. |
| 7 | ResourcePackStackPacket | Sent to client in response to ResourcePackClientResponsePacket with info on current resource pack stack. |
| 8 | ResourcePackClientResponsePacket | Sent to MinecraftGame to complete the resource pack loading process. |
| 9 | TextPacket | Used for commands, messages, and other info printed to the screen. Most of which are server->client or server broadcasted to all clients, but some cases have a client to other client via the server |
| 10 | SetTimePacket | Every so often (and at login) the server sends the current time to the client, and additionally the client can set the server time through 2 commands: DayLockCommand and TimeCommand |
| 11 | StartGamePacket | The player movement mode is also specified here, see ServerAuthMovementMode enum documentation for details on the modes. |
| 12 | AddPlayerPacket | A new player joins the game; the server sends this packet to the other players. |
| 13 | AddActorPacket | Newly created entities on server use AddActorPacket to notify clients that they exist. |
| 14 | RemoveActorPacket | This is sent to the client to confirm which entity is being removed. This is done by sending an ActorUniqueID |
| 16 | ServerPlayerPostMovePositionPacket | Is currently only used for debug draw. Packets will not be sent if debug draw is not available. |
| 17 | TakeItemActorPacket | From this the item and count is turned into an item and the transaction is handled afterwards. |
| 21 | UpdateBlockPacket | This happens often. Luckily, the packets are small. |
| 27 | ActorEventPacket | Ranges from a crossbow being ready to fire to taming animals..., some of which may be obsolete (frex, ADD_PLAYER_LEVELS) |
| 29 | UpdateAttributesPacket | Occasionally updating player attributes (buffs/debuffs, health, etc) |
| 32 | MobArmorEquipmentPacket | This is related to MobEquipmentPackets, but armor specifically and passes ALL equipment changes at once instead of one slot at a time. |
| 33 | InteractPacket | Used for inventory button press and in _updateInteraction() for a variety of purposes. From the client. |
| 36 | PlayerActionPacket | The expected actions change depending on the ServerAuthMovementMode specified in the StartGamePacket. See the PlayerActionType enum for details on which have differing behavior. See also PlayerAuth... |
| 38 | HurtArmorPacket | Sends the damage taken after armor is taken into account. This looks like it is trying to be phased out, this is not sent while the ItemStackNetManagerServer is active. From the server. |
| 40 | SetActorMotionPacket | It is primarily relevant for client predicted entities like the player or a boat or horse they are in control of. For most other actor types it does nothing.<br> This is one of the packets that can... |
| 41 | SetActorLinkPacket | Sent when the player starts riding something. Two are sent at a time for some reason. |
| 43 | SetSpawnPositionPacket | see RespawnPacket |
| 44 | AnimatePacket | Combination of server bound and client bound packets to trigger animations. |
| 45 | RespawnPacket | For some reason each respawn 1 packet is sent from the client and 3 are sent from the server. |
| 52 | CraftingDataPacket | Sent from the server on level startup to send all recipes to the client. |
| 54 | GuiDataPickItemPacket | This is only used when players use pick block, a command is used, tests, and some 3rd party content. |
| 58 | LevelChunkPacket | Used to start a chunk transaction. |
| 59 | SetCommandsEnabledPacket | see SimpleEventPacket |
| 60 | SetDifficultyPacket | Used for when a client changes difficulty through the menu or when the server changes the difficulty. |
| 62 | SetPlayerGameTypePacket | The client handles the change of the UI element (the gametype dropdown, although this can be avoided by changing via command or on the server), then the client sends a packet to the server, then th... |
| 63 | PlayerListPacket | Sent from the Server at the start of the game or when a player is added to all clients. Lists the players. |
| 64 | SimpleEventPacket | This is fired from the client to the server and a SetCommandsEnabledPacket is sent back when enabling commands. |
| 66 | SpawnExperienceOrbPacket | Note: This can be seen as "ContainerWantSetSlotPacket" when sent from client to server. Currently, the client handles side-effects relating to it's own inventory, regardless of the success of the o... |
| 68 | MapInfoRequestPacket | If the server finds the map, it sends the data back. If it can't find the map, it creates it and sends the map and data back. (the map creation data packet and the map data packet are separate pack... |
| 69 | RequestChunkRadiusPacket | This packet is to make sure that the server expands/shrinks first. Additionally for ClientSide Chunk Generation we can send a byte, based on client's hardware capabilities what is the max chunk rad... |
| 72 | GameRulesChangedPacket | Informs client about any changes to the game rules. |
| 75 | ShowCreditsPacket | That packet is sent to the client. When the credits have concluded, a packet is sent back to the server to let it know to reinstate the player watching the credits. |
| 78 | CommandBlockUpdatePacket | Sent when you close the command block screen on the client. |
| 82 | ResourcePackDataInfoPacket | Sent from the serverFileChunkUploader during the initialization of the file uploader. This packet is sent to the primary client. |
| 88 | SetTitlePacket | There are 2 commands associated with it: title and titleraw. Both of which have functionality to change fade in/out time for titles, sub titles, and action bar text. titleraw is using json to forma... |
| 89 | AddBehaviorTreePacket | For automation |
| 91 | ShowStoreOfferPacket | The server can redirect the user to a 3rd party server page, to a marketplace offer description page, or to a dressing room page containing desired offer. |
| 92 | PurchaseReceiptPacket | Sent from the client after we make a purchase in the store OR if we login and our entitlements are verified. It sends a vector of purchase receipts(string).There is a handler and a multiple senders. |
| 93 | PlayerSkinPacket | Sent from the client to server, then processed and broadcasted to all clients. This is used by third-party(3P) servers to send custom geometry. |
| 95 | AutomationClientConnectPacket | Only used though command to connect to server URLs. This is primarily used by EDU for connecting to their companion apps and other external applications through web sockets. Some mods/3rd party pac... |
| 98 | NpcRequestPacket | A request is made from the client during an interaction with an NPC then the request is processed by the server. Actor MUST have the NPCComponent to be handled. We currently only use this for EDU, ... |
| 99 | PhotoTransferPacket | When the player uses the camera item or adds a photo to the scrapbook it sends the photo to the server, then the server sends a response back on whether that was successful or not. Either uploads a... |
| 100 | ModalFormRequestPacket | Not sent from vanilla. The feature is meant for third-party servers to be able to drive dynamic ui forms. The request comes with some JSON that describes a custom UI screen thirdparty uses.Server->... |
| 102 | ServerSettingsRequestPacket | It is also an empty packet. There is no handler for this packet, should be removed. |
| 104 | ShowProfilePacket | The only use in vanilla is a test command called ProfileCommand. It makes the user's xbox profile popup. |
| 106 | RemoveObjectivePacket | This is just the name of the objective. |
| 108 | SetScorePacket | Sets the scoreboard which is used for 3rd party content. |
| 109 | LabTablePacket | The packet can be fired from the client through the UI or from the server during updates. |
| 110 | UpdateBlockSyncedPacket | Variation of UpdateBlockSyncedPacket that includes information to sync entities with renderchunk generation. Occasionally when blocks change a sync message is sent and during the change on the dime... |
| 111 | MoveActorDeltaPacket | Each position, rotation and head-rotation component is sent as an independent optional, accompanied by flags indicating whether the actor is on the ground and whether this is a teleport. |
| 112 | SetScoreboardIdentityPacket | Send an update packet for a player identity definition iff a tracked player has logged in with a different display name. |
| 113 | SetLocalPlayerAsInitializedPacket | Client tells the server that the client is ready to roll. |
| 114 | UpdateSoftEnumPacket | This allows someone to sync between server and client tags and enums on mobs or on the level. |
| 115 | NetworkStackLatencyPacket | DEPRECATED. Was for testing/debug/telemetry: Used to provide ping time to in game debug graph, also for realms telemetry of actual in game latency. Sent from both client & server. |
| 118 | SpawnParticleEffectPacket | This is not used for much anymore, only the Particle command (spawn particle by name at a location) and for ScriptServerSpawnParticleAttachedToActor and ScriptServerSpawnParticleInWorldEvent. |
| 121 | NetworkChunkPublisherUpdatePacket | Used (from the server) when a user's Chunk View moves, I.e. the area that determines what chunks exist. For ClientSideGeneration we also send the client a list of ChunkPos that the Server will full... |
| 122 | BiomeDefinitionListPacket | - mBiomeData: map of biome string indices to biome definition data. - mStringList: list of biome name strings. |
| 123 | LevelSoundEventPacket | Most sounds get launched on server and replicated to clients, but a handful of player initiated sounds are launched on their client and replicated through the network. (In most of the codebase 'Eve... |
| 125 | LecternUpdatePacket | It is a request from the client to either turn the page in the lectern or drop the book. |
| 129 | ClientCacheStatusPacket | Sent by the Client once, at login, to communicate if it supports the client blob cache protocol or not. <br> Documented in <a href=https://github.com/Mojang/bedrock-docs/blob/master/GameplaySystems... |
| 130 | OnScreenTextureAnimationPacket | Sent from the player (and in one case from the village) to make those really cool animated effects for the hero of the village and the totem saving you. Just an id (unsigned int). At least thats wh... |
| 131 | MapCreateLockedCopyPacket | It sends the original map id and the new map id. On the server it follows a similar process to creating a new map, sends the data and the map info to the client. |
| 132 | StructureTemplateDataRequestPacket | This is used to kick off the process of loading and returning a structure in a Tag from the server back to the client. Currently this functionality is completely disabled and does nothing. |
| 133 | StructureTemplateDataResponsePacket | The client sends a packet to the server, from there the structure is built and then put into a Tag where it is sent back to the client, from there you can view the structure in the Structure Block ... |
| 135 | ClientCacheBlobStatusPacket | Sent periodically by the client to update the server on which blob it has (ACK) and which blobs it is lacking (MISS). |
| 136 | ClientCacheMissResponsePacket | Any missing blob should just be thrown into one of these packet ASAP and sent. This is actually how chunk data gets to the client the first time. |
| 137 | EducationSettingsPacket | Currently transmits EducationLevelSettings to all clients when the game is starting. |
| 138 | EmotePacket | Sent in both directions; by client to request that an emote is played and then from the server to the clients to indicate which player needs to now emote. |
| 139 | MultiplayerSettingsPacket | This is used by EDU for joining players and removing players from your session, the settings (there is only one) is an enum for enabling/disabling/refreshing multiplayer join codes. Starts on the c... |
| 140 | SettingsCommandPacket | Used when the player changes the world settings like doDayNightCycle or WeatherCycle via the world settings menu |
| 141 | AnvilDamagePacket | Only used when Item Stack Net Manager is disabled on the server. Sends the position of the anvil that is requesting to be damaged from the client. |
| 144 | PlayerAuthInputPacket | These are for Server Authoritative Movement to sync all player input with the server. |
| 145 | CreativeContentPacket | Sent once by the server on startup to tell clients all of the items that can show up in the creative menu and recipe book. |
| 150 | CodeBuilderPacket | This is EDU exclusively.It is sent once from _sendLevelData() in the start of a game from the server, and once per CodeBuilderCommand |
| 154 | PositionTrackingDBClientRequestPacket | Client to server packet for server authoratative runtime database (with persistent LevelStorage backup) designed primarily to track lodestone stuff. See Position Tracking DB Notes.md in bedrock-doc... |
| 157 | MotionPredictionHintsPacket | This is from the server when spatial optimizations are enabled and the server does not send a spatial update. |
| 158 | AnimateEntityPacket | Several properties can be specified in the following order:</br> - The name of the animation (a string) that the specified entities are to play.</br> - The next state to transition to (a string) on... |
| 159 | CameraShakePacket | It may be used to queue or stop a camera shake |
| 160 | PlayerFogPacket | This is the packet that tracks the active fog stack from the server so the local players can apply different fog settings. |
| 161 | CorrectPlayerMovePredictionPacket | Used only in server authoritative movement mode, see ServerAuthMovementMode documentation.<br> Since it is sent to the specified client the target player is implied to be the receiver.<br> It is an... |
| 162 | ItemRegistryPacket | This packet needs to be sent immediately after the StartGamePacket for primary clients. |
| 165 | SyncActorPropertyPacket | Intended to one day replace SynchedActorData. |
| 168 | SimulationTypePacket | - mSimType: an enum representing the simulation type to switch to. |
| 174 | SubChunkPacket | Contains subchunk terrain data, heightmaps, and optional blob cache IDs. |
| 176 | PlayerStartItemCooldownPacket | Packet sent by the player to start the cooldown on an item. |
| 180 | DimensionDataPacket | Contains dimension definition data including height bounds and generator type for each dimension. |
| 184 | RequestAbilityPacket | Once changed, the server will broadcast the updated state of abilities for that player. If the request is rejected, the caller will receive their reverted state of Abilities. Can only be used to mo... |
| 185 | RequestPermissionsPacket | Can only be used by Operators or Hosts. |
| 188 | UpdateAdventureSettingsPacket | Sent by the server to update the state of AdventureSettings. Replaces the AdventureSettingsPacket for updating AdventureSettings from server to client. |
| 189 | DeathInfoPacket | mDeathCauseMessage: is untranslated cause of death string vector returned from ActorDamageSource |
| 192 | ServerStatsPacket | Sent from server. |
| 193 | *193 | This is the initial packet sent from the client to initiate a connection. NOTE: this packet should not contain anything other than the client version, don't add new data here. |
| 195 | GameTestResultsPacket | Internal Text Packet |
| 196 | UpdateClientInputLocksPacket | Used to update the players input permissions. Sends the full permission set and the server position of the player at the time the permission was modified. |
| 308 | SetHudPacket | This packet will toggle the HUD visibility. |
| 310 | ClientboundCloseFormPacket | This will only have an affect if the client currently has a server form on the UI stack. |
| 312 | ServerboundLoadingScreenPacket | In order for the client to send a packet with StartLoadingScreen, the server needs to anticipate that this packet is coming. If the server doesn't expect that we are about to start a loading screen... |
| 313 | JigsawStructureDataPacket | Sends the serialized jigsaw rule JSON to the client as it's needed on both the client and server. |
| 314 | CurrentStructureFeaturePacket | Sends the name of the Structure Feature the player is currently occupying to the client. If the player is not in a structure, this packet contains an empty string. |
| 317 | ContainerRegistryCleanupPacket | Whenever the serverside ContainerRegistry does a clean, identifiers for the removed containers are gathered in a ContainerRegistryCleanUp packet and sent to the client so that the clientside contai... |
| 318 | MovementEffectPacket | These MovementEffects can be client-predicted. Ex: Fireworks Rockets used while gliding send this packet to the client so they know the exact duration of the GLIDE_BOOST MovementEffect. |
| 320 | CameraAimAssistPresetsPacket | Sent by the server to clients for initializing and updating the client aim-assist registry. AddToExisting operations are sent by the server when new presets/categories are added to the registry thr... |
| 321 | *321 | Sent by clients to the server for activating/deactivating aim-assist. Activation uses the CameraPreset Id for server-side lookup and uses its aim_assist field for aim-assist activation settings. |
| 322 | ClientMovementPredictionSyncPacket | Only used in Server-Authoritative Movement. Sent periodically if the client has received corrections from the server. Contains information about client-predictions that are relevant to movement. |
| 323 | UpdateClientOptionsPacket | The values in this packet are originally synced through the Connection Request and then updated via this packet. |
| 324 | PlayerVideoCapturePacket | Internal |
| 325 | PlayerUpdateEntityOverridesPacket | Updates client entity property override data. Sets/removes an override for the indicated property for a specific entity on a client or clears all overrides for that entity. |
| 326 | PlayerLocationPacket | Sent by PlayerLocationSender when a player position changes beyond a certain angle. |
| 338 | CameraSplinePacket | Sent by the server to clients for initializing custom spline data that can be played later through the camera command. |
| 339 | CameraAimAssistActorPriorityPacket | Sent by the server to clients for updating the actor priority for client aim-assist systems. |
| 344 | SyncWorldClocksPacket | Sent from the server when a client joins to initialize all world clocks for the client and periodically to all clients to keep them in sync. It is also sent to all clients when a world clock's paus... |
| 357 | SetPassengerOfBlockPacket | Sent when an actor starts or stops riding a block. |
| 358 | ServerboundCursorItemDragPacket | Sent from the client when a cursor item split drag starts or stops. |
| 361 | ChatPacket | Carries a Chat Service signature that receiving clients verify. The hosting server relays the signed block unmodified, may decorate around it, and chooses the room it goes to. |
| 364 | PlayerToggleArmorVisibilityRequestPacket | The server derives the player identity from the connection. |
| 367 | VirtualContainerClosePacket | Request is server-to-client. Closed is client-to-server for opening failure, user close, or acknowledgement of a server request. Confirmed is server-to-client after inventory work drains. Successfu... |

