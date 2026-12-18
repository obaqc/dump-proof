# IDA function capture

Database: Windows Client 26.70.i64; session ab1c78d6; AMD64.

```json
{
  "addr": "0x146C7D370",
  "code": "__int64 __fastcall sub_146C7D370(__int64 a1)\n{\n  __int64 v2; // rax\n  _QWORD *v3; // rax\n  __int64 v4; // rcx\n  __int16 *v5; // rax\n  __int64 result; // rax\n  __int64 v7; // rax\n  __int64 v8; // rax\n  __int64 v9; // rax\n  __int16 *v10; // [rsp+30h] [rbp-78h] BYREF\n  __int64 v11; // [rsp+38h] [rbp-70h]\n  _QWORD v12[2]; // [rsp+40h] [rbp-68h] BYREF\n  _QWORD v13[2]; // [rsp+50h] [rbp-58h] BYREF\n  _BYTE v14[72]; // [rsp+60h] [rbp-48h] BYREF\n\n  sub_146C7EB00(); /*0x146c7d37b*/\n  v2 = sub_146D52250(a1 + 24); /*0x146c7d384*/\n  if ( *(_DWORD *)(v2 + 96) == -725460880 && (v3 = *(_QWORD **)(v2 + 104)) != nullptr ) /*0x146c7d399*/\n  {\n    v4 = v3[5]; /*0x146c7d39b*/\n    if ( v3[6] < 0x10u ) /*0x146c7d3a4*/\n      v5 = (__int16 *)(v3 + 3); /*0x146c7d3c3*/\n    else\n      v5 = (__int16 *)v3[3]; /*0x146c7d3a6*/\n    v10 = v5; /*0x146c7d3c7*/\n    v11 = v4; /*0x146c7d3cc*/\n  }\n  else\n  {\n    v10 = word_150817842; /*0x146c7d3b3*/\n    v11 = 28; /*0x146c7d3b8*/\n  }\n  result = sub_146D52630((unsigned int)v14, a1, -485044359, (unsigned int)&v10, 0, 0, v10, v11); /*0x146c7d3f1*/\n  v14[57] = 1; /*0x146c7d3f6*/\n  if ( !v14[56] )\n  {\n    LODWORD(v10) = 193; /*0x146c7d408*/\n    v13[0] = \"[cereal:packet]\"; /*0x146c7d417*/\n    v13[1] = 15; /*0x146c7d41c*/\n    v7 = sub_141EE2C40(v14, v13, &v10); /*0x146c7d434*/\n    v12[0] = \"[cereal:packet_details]\"; /*0x146c7d440*/\n    v12[1] = 23; /*0x146c7d445*/\n    v8 = sub_146C7ECB0(\n           v7,\n           v12,\n           \"This is the initial packet sent from the client to initiate a connection.  NOTE: this packet should not conta\"\n           \"in anything other than the client version, don't add new data here.\");\n    v9 = sub_146C7F2F0(v8); /*0x146c7d465*/\n    return sub_146D534E0(v9); /*0x146c7d46d*/\n  }\n  return result; /*0x146c7d473*/\n}",
  "refs": [
    {
      "addr": "0x146c7eb00",
      "name": "sub_146C7EB00"
    },
    {
      "addr": "0x146d52250",
      "name": "sub_146D52250"
    },
    {
      "addr": "0x150817842",
      "name": "word_150817842"
    },
    {
      "addr": "0x146d52630",
      "name": "sub_146D52630"
    },
    {
      "addr": "0x15095282a",
      "name": "aCerealPacket",
      "string": "[cereal:packet]"
    },
    {
      "addr": "0x141ee2c40",
      "name": "sub_141EE2C40"
    },
    {
      "addr": "0x15095f4b2",
      "name": "aCerealPacketDe",
      "string": "[cereal:packet_details]"
    },
    {
      "addr": "0x146c7ecb0",
      "name": "sub_146C7ECB0"
    },
    {
      "addr": "0x150b67daa",
      "name": "aThisIsTheIniti",
      "string": "This is the initial packet sent from the client to initiate a connection.  NOTE: this packet should not contain anything other than the client version, don't add new data here."
    },
    {
      "addr": "0x146c7f2f0",
      "name": "sub_146C7F2F0"
    },
    {
      "addr": "0x146d534e0",
      "name": "sub_146D534E0"
    }
  ]
}
```
