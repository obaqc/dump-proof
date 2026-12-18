# IDA function capture

Database: Windows Client 26.70.i64; session ab1c78d6; AMD64.

```json
{
  "addr": "0x146F0D860",
  "code": "__int64 __fastcall sub_146F0D860(__int64 a1)\n{\n  __int64 v2; // rax\n  _QWORD *v3; // rax\n  __int64 v4; // rcx\n  char *v5; // rax\n  __int64 result; // rax\n  __int64 v7; // rax\n  __int64 v8; // rax\n  __int64 v9; // rax\n  char *v10; // [rsp+30h] [rbp-78h] BYREF\n  __int64 v11; // [rsp+38h] [rbp-70h]\n  _QWORD v12[2]; // [rsp+40h] [rbp-68h] BYREF\n  _QWORD v13[2]; // [rsp+50h] [rbp-58h] BYREF\n  _BYTE v14[72]; // [rsp+60h] [rbp-48h] BYREF\n\n  sub_146F0F070(); /*0x146f0d86b*/\n  v2 = sub_146FC2620(a1 + 24); /*0x146f0d874*/\n  if ( *(_DWORD *)(v2 + 96) == -725460880 && (v3 = *(_QWORD **)(v2 + 104)) != nullptr ) /*0x146f0d889*/\n  {\n    v4 = v3[5]; /*0x146f0d88b*/\n    if ( v3[6] < 0x10u ) /*0x146f0d894*/\n      v5 = (char *)(v3 + 3); /*0x146f0d8b3*/\n    else\n      v5 = (char *)v3[3]; /*0x146f0d896*/\n    v10 = v5; /*0x146f0d8b7*/\n    v11 = v4; /*0x146f0d8bc*/\n  }\n  else\n  {\n    v10 = byte_150817093; /*0x146f0d8a3*/\n    v11 = 27; /*0x146f0d8a8*/\n  }\n  result = sub_146FC2A20((unsigned int)v14, a1, -2032182483, (unsigned int)&v10, 0, 0, v10, v11); /*0x146f0d8e1*/\n  v14[57] = 1; /*0x146f0d8e6*/\n  if ( !v14[56] ) /*0x146f0d8f6*/\n  {\n    LODWORD(v10) = 321; /*0x146f0d8f8*/\n    v13[0] = \"[cereal:packet]\"; /*0x146f0d907*/\n    v13[1] = 15; /*0x146f0d90c*/\n    v7 = sub_141EE2C40(v14, v13, &v10); /*0x146f0d924*/\n    v12[0] = \"[cereal:packet_details]\"; /*0x146f0d930*/\n    v12[1] = 23; /*0x146f0d935*/\n    v8 = sub_146F10020( /*0x146f0d94d*/\n           v7,\n           v12,\n           \"\\n\"\n           \"\\tSent by clients to the server for activating/deactivating aim-assist.\\n\"\n           \"\\tActivation uses the CameraPreset Id for server-side lookup and uses its aim_assist field\\n\"\n           \"\\tfor aim-assist activation settings.\\n\"\n           \"\\t\");\n    v9 = sub_146F10660(v8); /*0x146f0d955*/\n    return sub_146FC38E0(v9); /*0x146f0d95d*/\n  }\n  return result; /*0x146f0d963*/\n}",
  "refs": [
    {
      "addr": "0x146f0f070",
      "name": "sub_146F0F070"
    },
    {
      "addr": "0x146fc2620",
      "name": "sub_146FC2620"
    },
    {
      "addr": "0x150817093",
      "name": "byte_150817093"
    },
    {
      "addr": "0x146fc2a20",
      "name": "sub_146FC2A20"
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
      "addr": "0x146f10020",
      "name": "sub_146F10020"
    },
    {
      "addr": "0x150bbba0f",
      "name": "aSentByClientsT",
      "string": "\n\tSent by clients to the server for activating/deactivating aim-assist.\n\tActivation uses the CameraPreset Id for server-side lookup and uses its aim_assist field\n\tfor aim-assist activation settings.\n\t"
    },
    {
      "addr": "0x146f10660",
      "name": "sub_146F10660"
    },
    {
      "addr": "0x146fc38e0",
      "name": "sub_146FC38E0"
    }
  ]
}
```
