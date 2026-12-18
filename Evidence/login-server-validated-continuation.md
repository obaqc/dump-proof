# Validated Login continuation and callers

Windows Client 26.70.i64; AMD64; session ab1c78d6. Source diagnostic separates source types from machine ABI.

```json
{
  "pseudocode": {
    "addr": "0x147647FB0",
    "code": "// Hidden C++ exception states: #wind=13\n__int64 __fastcall sub_147647FB0(__int64 a1, const void *a2, __int64 a3, __int64 a4, __int64 a5)\n{\n  __int64 v8; // rsi\n  _QWORD *v9; // rcx\n  __int64 v10; // rax\n  __int64 v11; // rax\n  __int128 v12; // kr00_16\n  char *v13; // r15\n  char *v14; // rax\n  volatile signed __int32 *v15; // rdi\n  volatile signed __int32 *v16; // rsi\n  volatile signed __int32 *v17; // rsi\n  volatile signed __int32 *v18; // rsi\n  volatile signed __int32 *v19; // rsi\n  __int64 result; // rax\n  volatile signed __int32 *v21; // rsi\n  _BYTE v22[184]; // [rsp+170h] [rbp-58h] BYREF\n  __int128 v23; // [rsp+228h] [rbp+60h]\n  _BYTE v24[384]; // [rsp+238h] [rbp+70h] BYREF\n  _BYTE v25[128]; // [rsp+3B8h] [rbp+1F0h] BYREF\n  char v26; // [rsp+438h] [rbp+270h]\n  _QWORD Src[23]; // [rsp+440h] [rbp+278h] BYREF\n  __int128 v28; // [rsp+4F8h] [rbp+330h]\n  _BYTE v29[384]; // [rsp+508h] [rbp+340h] BYREF\n  _BYTE v30[128]; // [rsp+688h] [rbp+4C0h] BYREF\n  char v31; // [rsp+708h] [rbp+540h]\n  __int64 (__fastcall **v32)(); // [rsp+710h] [rbp+548h] BYREF\n  char *v33; // [rsp+718h] [rbp+550h]\n  _QWORD v34[4]; // [rsp+750h] [rbp+588h] BYREF\n  __int128 v35; // [rsp+770h] [rbp+5A8h]\n  char v36; // [rsp+780h] [rbp+5B8h]\n  __int64 v37; // [rsp+788h] [rbp+5C0h]\n  __int128 v38; // [rsp+790h] [rbp+5C8h] BYREF\n  char *v39; // [rsp+7A0h] [rbp+5D8h]\n  char *v40; // [rsp+7A8h] [rbp+5E0h]\n  char *v41; // [rsp+7B0h] [rbp+5E8h]\n  __int128 v42; // [rsp+7B8h] [rbp+5F0h] BYREF\n  __int64 v43; // [rsp+7C8h] [rbp+600h] BYREF\n  volatile signed __int32 *v44; // [rsp+7D0h] [rbp+608h]\n  __int128 v45; // [rsp+7D8h] [rbp+610h]\n  __int128 v46; // [rsp+7E8h] [rbp+620h] BYREF\n  __int64 v47; // [rsp+800h] [rbp+638h]\n  void *v48; // [rsp+808h] [rbp+640h]\n  __int64 v49; // [rsp+810h] [rbp+648h]\n\n  v49 = -2; /*0x147647fd2*/\n  v47 = a3; /*0x147647fe0*/\n  sub_140DFDE00(*(_QWORD *)(a1 + 1144), &v46, a2); /*0x147648003*/\n  v8 = *(_QWORD *)(a1 + 1136); /*0x147648009*/\n  Src[0] = a1; /*0x147648010*/\n  memcpy(&Src[1], a2, 0xB0u); /*0x147648027*/\n  v28 = 0; /*0x14764802f*/\n  v9 = (_QWORD *)v47; /*0x147648036*/\n  v10 = *(_QWORD *)(v47 + 8); /*0x14764803d*/\n  if ( v10 ) /*0x147648044*/\n  {\n    _InterlockedIncrement((volatile signed __int32 *)(v10 + 8)); /*0x147648046*/\n    v11 = v9[1]; /*0x14764804a*/\n  }\n  else\n  {\n    v11 = 0; /*0x147648050*/\n  }\n  *(_QWORD *)&v28 = *v9; /*0x147648055*/\n  *((_QWORD *)&v28 + 1) = v11; /*0x14764805c*/\n  sub_142B85460(v29, a4); /*0x147648070*/\n  v31 = 0; /*0x147648084*/\n  if ( *(_BYTE *)(a5 + 128) == 1 ) /*0x147648092*/\n  {\n    sub_140AC0EE0(v30); /*0x147648097*/\n    v31 = 1; /*0x14764809d*/\n  }\n  v34[0] = \"void __cdecl ServerNetworkHandler::_processValidatedLoginPacket(const NetworkIdentifier &, std::shared_ptr<Lo\" /*0x1476480ab*/\n           \"ginPacket>, const PlayerAuthenticationInfo &, const brstd::optional<MessToken> &)\";\n  v34[1] = 190; /*0x1476480b2*/\n  v34[2] = \"D:\\\\a\\\\_work\\\\1\\\\s\\\\handheld\\\\src\\\\common\\\\network\\\\ServerNetworkHandler.cpp\"; /*0x1476480c4*/\n  v34[3] = 67; /*0x1476480cb*/\n  v35 = xmmword_1505A5A10; /*0x1476480dd*/\n  v36 = 0; /*0x1476480e4*/\n  v37 = 0; /*0x1476480eb*/\n  v12 = v46; /*0x1476480fd*/\n  v45 = v46; /*0x147648104*/\n  v46 = 0; /*0x147648115*/\n  memcpy(v22, Src, sizeof(v22)); /*0x14764812d*/\n  v23 = v28; /*0x147648139*/\n  v28 = 0; /*0x147648144*/\n  sub_142B85460(v24, v29); /*0x147648151*/\n  v26 = 0; /*0x14764815e*/\n  if ( v31 == 1 ) /*0x14764816c*/\n  {\n    sub_140AC0EE0(v25); /*0x147648174*/\n    v26 = 1; /*0x14764817a*/\n  }\n  v33 = nullptr; /*0x147648187*/\n  v32 = off_1505A6520; /*0x147648199*/\n  v48 = (void *)(*((__int64 (__fastcall **)(__int64 (__fastcall ***)(), __int64))*off_1538E3BF8[0] + 1))( /*0x1476481b9*/\n                  off_1538E3BF8[0],\n                  720);\n  if ( !v48 ) /*0x1476481c8*/\n    sub_141320A60(720); /*0x147648498*/\n  v13 = (char *)v48; /*0x1476481d8*/\n  memcpy(v48, v22, 0xB8u); /*0x1476481e2*/\n  v39 = v13 + 184; /*0x1476481ee*/\n  *(_OWORD *)(v13 + 184) = v23; /*0x1476481f9*/\n  v23 = 0; /*0x147648212*/\n  v40 = v13 + 200; /*0x14764821c*/\n  sub_142B85460(v13 + 200, v24); /*0x147648226*/\n  v14 = (char *)v48; /*0x14764822c*/\n  *((_BYTE *)v48 + 712) = 0; /*0x147648233*/\n  if ( v26 == 1 ) /*0x147648244*/\n  {\n    v41 = v14 + 584; /*0x147648250*/\n    sub_140AC0EE0(v14 + 584); /*0x14764825a*/\n    v14 = (char *)v48; /*0x147648260*/\n    *((_BYTE *)v48 + 712) = 1; /*0x147648267*/\n  }\n  v33 = v14; /*0x14764826e*/\n  v38 = v12; /*0x147648275*/\n  v45 = 0; /*0x147648283*/\n  sub_147671380((unsigned int)&v43, v8, (unsigned int)v34, (unsigned int)&v38, (__int64)&v32); /*0x1476482ae*/\n  v42 = 0; /*0x1476482b4*/\n  if ( v44 ) /*0x1476482c5*/\n  {\n    _InterlockedIncrement(v44 + 2); /*0x1476482c7*/\n    v15 = v44; /*0x1476482cb*/\n  }\n  else\n  {\n    v15 = nullptr; /*0x1476482d4*/\n  }\n  *(_QWORD *)&v42 = v43; /*0x1476482dd*/\n  *((_QWORD *)&v42 + 1) = v15; /*0x1476482e4*/\n  sub_14110A7C0(v8, &v42); /*0x1476482f5*/\n  if ( v26 == 1 ) /*0x147648302*/\n    sub_140923AA0(v25); /*0x147648307*/\n  sub_141360D00(v24); /*0x14764830f*/\n  v16 = *((volatile signed __int32 **)&v23 + 1); /*0x147648314*/\n  if ( *((_QWORD *)&v23 + 1) ) /*0x14764831b*/\n  {\n    if ( !_InterlockedDecrement((volatile signed __int32 *)(*((_QWORD *)&v23 + 1) + 8LL)) ) /*0x14764831d*/\n    {\n      (**(void (__fastcall ***)(volatile signed __int32 *))v16)(v16); /*0x14764832c*/\n      if ( !_InterlockedDecrement(v16 + 3) ) /*0x147648332*/\n        (*(void (__fastcall **)(volatile signed __int32 *))(*(_QWORD *)v16 + 8LL))(v16); /*0x147648342*/\n    }\n  }\n  v17 = *((volatile signed __int32 **)&v45 + 1); /*0x147648348*/\n  if ( *((_QWORD *)&v45 + 1) ) /*0x147648359*/\n  {\n    if ( !_InterlockedDecrement((volatile signed __int32 *)(*((_QWORD *)&v45 + 1) + 8LL)) ) /*0x14764835b*/\n    {\n      (**(void (__fastcall ***)(volatile signed __int32 *))v17)(v17); /*0x14764836a*/\n      if ( !_InterlockedDecrement(v17 + 3) ) /*0x147648370*/\n        (*(void (__fastcall **)(volatile signed __int32 *))(*(_QWORD *)v17 + 8LL))(v17); /*0x147648380*/\n    }\n  }\n  if ( v15 ) /*0x147648389*/\n  {\n    if ( !_InterlockedDecrement(v15 + 2) ) /*0x14764838b*/\n    {\n      (**(void (__fastcall ***)(volatile signed __int32 *))v15)(v15); /*0x14764839a*/\n      if ( !_InterlockedDecrement(v15 + 3) ) /*0x1476483a0*/\n        (*(void (__fastcall **)(volatile signed __int32 *))(*(_QWORD *)v15 + 8LL))(v15); /*0x1476483b0*/\n    }\n  }\n  if ( v31 == 1 ) /*0x1476483bd*/\n    sub_140923AA0(v30); /*0x1476483c2*/\n  sub_141360D00(v29); /*0x1476483ca*/\n  v18 = *((volatile signed __int32 **)&v28 + 1); /*0x1476483cf*/\n  if ( *((_QWORD *)&v28 + 1) ) /*0x1476483d9*/\n  {\n    if ( !_InterlockedDecrement((volatile signed __int32 *)(*((_QWORD *)&v28 + 1) + 8LL)) ) /*0x1476483db*/\n    {\n      (**(void (__fastcall ***)(volatile signed __int32 *))v18)(v18); /*0x1476483ea*/\n      if ( !_InterlockedDecrement(v18 + 3) ) /*0x1476483f0*/\n        (*(void (__fastcall **)(volatile signed __int32 *))(*(_QWORD *)v18 + 8LL))(v18); /*0x147648400*/\n    }\n  }\n  v19 = *((volatile signed __int32 **)&v46 + 1); /*0x147648406*/\n  if ( *((_QWORD *)&v46 + 1) ) /*0x147648410*/\n  {\n    if ( !_InterlockedDecrement((volatile signed __int32 *)(*((_QWORD *)&v46 + 1) + 8LL)) ) /*0x147648412*/\n    {\n      (**(void (__fastcall ***)(volatile signed __int32 *))v19)(v19); /*0x147648421*/\n      if ( !_InterlockedDecrement(v19 + 3) ) /*0x147648427*/\n        (*(void (__fastcall **)(volatile signed __int32 *))(*(_QWORD *)v19 + 8LL))(v19); /*0x147648437*/\n    }\n  }\n  result = v47; /*0x14764843d*/\n  v21 = *(volatile signed __int32 **)(v47 + 8); /*0x147648444*/\n  if ( v21 && !_InterlockedDecrement(v21 + 2) ) /*0x14764844d*/\n  {\n    result = (**(__int64 (__fastcall ***)(volatile signed __int32 *))v21)(v21); /*0x14764845c*/\n    if ( !_InterlockedDecrement(v21 + 3) ) /*0x147648462*/\n      return (*(__int64 (__fastcall **)(volatile signed __int32 *))(*(_QWORD *)v21 + 8LL))(v21); /*0x147648472*/\n  }\n  return result; /*0x147648478*/\n}",
    "refs": [
      {
        "addr": "0x140dfde00",
        "name": "sub_140DFDE00"
      },
      {
        "addr": "0x1500cbf30",
        "name": "memcpy"
      },
      {
        "addr": "0x142b85460",
        "name": "sub_142B85460"
      },
      {
        "addr": "0x140ac0ee0",
        "name": "sub_140AC0EE0"
      },
      {
        "addr": "0x150ba3f6c",
        "name": "aVoidCdeclServe",
        "string": "void __cdecl ServerNetworkHandler::_processValidatedLoginPacket(const NetworkIdentifier &, std::shared_ptr<LoginPacket>, const PlayerAuthenticationInfo &, const brstd::optional<MessToken> &)"
      },
      {
        "addr": "0x15085e645",
        "name": "aDAWork1SHandhe_256",
        "string": "D:\\a\\_work\\1\\s\\handheld\\src\\common\\network\\ServerNetworkHandler.cpp"
      },
      {
        "addr": "0x1505a5a10",
        "name": "xmmword_1505A5A10"
      },
      {
        "addr": "0x1505a6520",
        "name": "off_1505A6520"
      },
      {
        "addr": "0x1538e3bf8",
        "name": "off_1538E3BF8"
      },
      {
        "addr": "0x141320a60",
        "name": "sub_141320A60"
      },
      {
        "addr": "0x147671380",
        "name": "sub_147671380"
      },
      {
        "addr": "0x14110a7c0",
        "name": "sub_14110A7C0"
      },
      {
        "addr": "0x140923aa0",
        "name": "sub_140923AA0"
      },
      {
        "addr": "0x141360d00",
        "name": "sub_141360D00"
      }
    ]
  },
  "xrefs": {
    "result": [
      {
        "target": "0x147647FB0",
        "resolved_addr": "0x147647fb0",
        "direction": "to",
        "xref_type": "any",
        "data": [
          {
            "direction": "to",
            "addr": "0x147646b13",
            "from": "0x147646b13",
            "to": "0x147647fb0",
            "type": "code",
            "fn": {
              "addr": "0x147646520",
              "name": "sub_147646520",
              "size": "0x108c"
            }
          },
          {
            "direction": "to",
            "addr": "0x14767694a",
            "from": "0x14767694a",
            "to": "0x147647fb0",
            "type": "code",
            "fn": {
              "addr": "0x1476768e0",
              "name": "sub_1476768E0",
              "size": "0x96"
            }
          },
          {
            "direction": "to",
            "addr": "0x151f6cc40",
            "from": "0x151f6cc40",
            "to": "0x147647fb0",
            "type": "data",
            "fn": null
          },
          {
            "direction": "to",
            "addr": "0x1541d260c",
            "from": "0x1541d260c",
            "to": "0x147647fb0",
            "type": "data",
            "fn": null
          }
        ],
        "next_offset": null,
        "total": 4,
        "error": null
      }
    ]
  }
}
```
