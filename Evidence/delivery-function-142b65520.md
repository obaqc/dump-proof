# Network packetization callee investigation

Windows Client 26.70.i64; AMD64; session ab1c78d6. Check truncation markers; caller relationship is not handler identification.

```json
{
  "addr": "0x142B65520",
  "code": "_QWORD *__fastcall sub_142B65520(_QWORD *a1, int a2)\n{\n  switch ( a2 ) /*0x142b65540*/\n  {\n    case 1: /*0x142b65540*/\n      sub_142B71770(a1); /*0x142b66163*/\n      break; /*0x142b66168*/\n    case 2: /*0x142b65540*/\n      sub_142B71980(a1); /*0x142b6576f*/\n      break; /*0x142b65774*/\n    case 3: /*0x142b65540*/\n      sub_142B71CB0(a1); /*0x142b65fea*/\n      break; /*0x142b65fef*/\n    case 4: /*0x142b65540*/\n      sub_142B71DC0(a1); /*0x142b658e8*/\n      break; /*0x142b658ed*/\n    case 5: /*0x142b65540*/\n      sub_142B71680(a1); /*0x142b65572*/\n      break; /*0x142b65577*/\n    case 6: /*0x142b65540*/\n      sub_142B721E0(a1); /*0x142b65610*/\n      break; /*0x142b65615*/\n    case 7: /*0x142b65540*/\n      sub_142B722D0(a1); /*0x142b65c28*/\n      break; /*0x142b65c2d*/\n    case 8: /*0x142b65540*/\n      sub_142B72470(a1); /*0x142b65cd1*/\n      break; /*0x142b65cd6*/\n    case 9: /*0x142b65540*/\n      sub_142B726A0(a1); /*0x142b65554*/\n      break; /*0x142b65559*/\n    case 10: /*0x142b65540*/\n      sub_142B72590(a1); /*0x142b65f8f*/\n      break; /*0x142b65f94*/\n    case 11: /*0x142b65540*/\n      sub_142B727F0(a1); /*0x142b656b9*/\n      break; /*0x142b656be*/\n    case 12: /*0x142b65540*/\n      sub_142B72F80(a1); /*0x142b66004*/\n      break; /*0x142b66009*/\n    case 13: /*0x142b65540*/\n      sub_142B729C0(a1); /*0x142b66093*/\n      break; /*0x142b66098*/\n    case 14: /*0x142b65540*/\n      sub_142B736D0(a1); /*0x142b657f1*/\n      break; /*0x142b657f6*/\n    case 15: /*0x142b65540*/\n      sub_142B72C50(a1); /*0x142b65b72*/\n      break; /*0x142b65b77*/\n    case 16: /*0x142b65540*/\n      sub_142B804D0(a1); /*0x142b6559a*/\n      break; /*0x142b6559f*/\n    case 17: /*0x142b65540*/\n      sub_142B72E80(a1); /*0x142b65748*/\n      break; /*0x142b6574d*/\n    case 18: /*0x142b65540*/\n      sub_142B731E0(a1); /*0x142b655c2*/\n      break; /*0x142b655c7*/\n    case 19: /*0x142b65540*/\n      sub_142B734A0(a1); /*0x142b660fb*/\n      break; /*0x142b66100*/\n    case 21: /*0x142b65540*/\n      sub_142B737E0(a1); /*0x142b6596a*/\n      break; /*0x142b6596f*/\n    case 22: /*0x142b65540*/\n      sub_142B75E80(a1); /*0x142b65755*/\n      break; /*0x142b6575a*/\n    case 25: /*0x142b65540*/\n      sub_142B73C70(a1); /*0x142b66052*/\n      break; /*0x142b66057*/\n    case 26: /*0x142b65540*/\n      sub_142B73E90(a1); /*0x142b65568*/\n      break; /*0x142b6556d*/\n    case 27: /*0x142b65540*/\n      sub_142B742D0(a1); /*0x142b65f0d*/\n      break; /*0x142b65f12*/\n    case 28: /*0x142b65540*/\n      sub_142B743E0(a1); /*0x142b6555e*/\n      break; /*0x142b65563*/\n    case 29: /*0x142b65540*/\n      sub_142B76CC0(a1); /*0x142b65ee6*/\n      break; /*0x142b65eeb*/\n    case 30: /*0x142b65540*/\n      sub_142B75490(a1); /*0x142b655ae*/\n      break; /*0x142b655b3*/\n    case 31: /*0x142b65540*/\n      sub_142B744F0(a1); /*0x142b65590*/\n      break; /*0x142b65595*/\n    case 32: /*0x142b65540*/\n      sub_142B74670(a1); /*0x142b656ac*/\n      break; /*0x142b656b1*/\n    case 33: /*0x142b65540*/\n      sub_142B74840(a1); /*0x142b65818*/\n      break; /*0x142b6581d*/\n    case 34: /*0x142b65540*/\n      sub_142B73FA0(a1); /*0x142b6565e*/\n      break; /*0x142b65663*/\n    case 35: /*0x142b65540*/\n      sub_142B740A0(a1); /*0x142b66045*/\n      break; /*0x142b6604a*/\n    case 36: /*0x142b65540*/\n      sub_142B74950(a1); /*0x142b66122*/\n      break; /*0x142b66127*/\n    case 38: /*0x142b65540*/\n      sub_142B74B70(a1); /*0x142b65dae*/\n      break; /*0x142b65db3*/\n    case 39: /*0x142b65540*/\n      sub_142B74D80(a1); /*0x142b66170*/\n      break; /*0x142b66175*/\n    case 40: /*0x142b65540*/\n      sub_142B74F10(a1); /*0x142b6562a*/\n      break; /*0x142b6562f*/\n    case 41: /*0x142b65540*/\n      sub_142B75FB0(a1); /*0x142b65d1f*/\n      break; /*0x142b65d24*/\n    case 42: /*0x142b65540*/\n      sub_142B75140(a1); /*0x142b65685*/\n      break; /*0x142b6568a*/\n    case 43: /*0x142b65540*/\n      sub_142B75250(a1); /*0x142b65f82*/\n      break; /*0x142b65f87*/\n    case 44: /*0x142b65540*/\n      sub_142B75370(a1); /*0x142b6573b*/\n      break; /*0x142b65740*/\n    case 45: /*0x142b65540*/\n      sub_142B735C0(a1); /*0x142b65f00*/\n      break; /*0x142b65f05*/\n    case 46: /*0x142b65540*/\n      sub_142B755A0(a1); /*0x142b65789*/\n      break; /*0x142b6578e*/\n    case 47: /*0x142b65540*/\n      sub_142B757D0(a1); /*0x142b6617d*/\n      break; /*0x142b66182*/\n    case 48: /*0x142b65540*/\n      sub_142B759F0(a1); /*0x142b65943*/\n      break; /*0x142b65948*/\n    case 49: /*0x142b65540*/\n      sub_142B75B00(a1); /*0x142b65c4f*/\n      break; /*0x142b65c54*/\n    case 50: /*0x142b65540*/\n      sub_142B75C80(a1); /*0x142b655cf*/\n      break; /*0x142b655d4*/\n    case 51: /*0x142b65540*/\n      sub_142B758E0(a1); /*0x142b65866*/\n      break; /*0x142b6586b*/\n    case 52: /*0x142b65540*/\n      sub_142B75D90(a1); /*0x142b657b0*/\n      break; /*0x142b657b5*/\n    case 54: /*0x142b65540*/\n      sub_142B741B0(a1); /*0x142b6561d*/\n      break; /*0x142b65622*/\n    case 56: /*0x142b65540*/\n      sub_142B760E0(a1); /*0x142b6572e*/\n      break; /*0x142b65733*/\n    case 58: /*0x142b65540*/\n      sub_142B76550(a1); /*0x142b6557c*/\n      break; /*0x142b65581*/\n    case 59: /*0x142b65540*/\n      sub_142B76660(a1); /*0x142b66108*/\n      break; /*0x142b6610d*/\n    case 60: /*0x142b65540*/\n      sub_142B76760(a1); /*0x142b65a2d*/\n      break; /*0x142b65a32*/\n    case 61: /*0x142b65540*/\n      sub_142B76870(a1); /*0x142b65ac9*/\n      break; /*0x142b65ace*/\n    case 62: /*0x142b65540*/\n      sub_142B76980(a1); /*0x142b6602b*/\n      break; /*0x142b66030*/\n    case 63: /*0x142b65540*/\n      sub_142B76DF0(a1); /*0x142b65651*/\n      break; /*0x142b65656*/\n    case 64: /*0x142b65540*/\n      sub_142B76F00(a1); /*0x142b660d4*/\n      break; /*0x142b660d9*/\n    case 65: /*0x142b65540*/\n      sub_142B77000(a1); /*0x142b660a0*/\n      break; /*0x142b660a5*/\n    case 66: /*0x142b65540*/\n      sub_142B771D0(a1); /*0x142b658ce*/\n      break; /*0x142b658d3*/\n    case 67: /*0x142b65540*/\n      sub_142B774F0(a1); /*0x142b66156*/\n      break; /*0x142b6615b*/\n    case 68: /*0x142b65540*/\n      sub_142B77800(a1); /*0x142b65586*/\n      break; /*0x142b6558b*/\n    case 69: /*0x142b65540*/\n      sub_142B772D0(a1); /*0x142b65637*/\n      break; /*0x142b6563c*/\n    case 70: /*0x142b65540*/\n      sub_142B773E0(a1); /*0x142b65678*/\n      break; /*0x142b6567d*/\n    case 72: /*0x142b65540*/\n      sub_142B78EC0(a1); /*0x142b66149*/\n      break; /*0x142b6614e*/\n    case 73: /*0x142b65540*/\n      sub_142B78490(a1); /*0x142b65b65*/\n      break; /*0x142b65b6a*/\n    case 74: /*0x142b65540*/\n      sub_142B77C00(a1); /*0x142b6613c*/\n      break; /*0x142b66141*/\n    case 75: /*0x142b65540*/\n      sub_142B78FD0(a1); /*0x142b65e23*/\n      break; /*0x142b65e28*/\n    case 76: /*0x142b65540*/\n      sub_142B77DD0(a1); /*0x142b6612f*/\n      break; /*0x142b66134*/\n    case 77: /*0x142b65540*/\n      sub_142B77F80(a1); /*0x142b65b17*/\n      break; /*0x142b65b1c*/\n    case 78: /*0x142b65540*/\n      sub_142B78250(a1); /*0x142b655a4*/\n      break; /*0x142b655a9*/\n    case 79: /*0x142b65540*/\n      sub_142B780F0(a1); /*0x142b65a61*/\n      break; /*0x142b65a66*/\n    case 80: /*0x142b65540*/\n      sub_142B77920(a1); /*0x142b66086*/\n      break; /*0x142b6608b*/\n    case 81: /*0x142b65540*/\n      sub_142B77AF0(a1); /*0x142b657d7*/\n      break; /*0x142b657dc*/\n    case 82: /*0x142b65540*/\n      sub_142B790D0(a1); /*0x142b65880*/\n      break; /*0x142b65885*/\n    case 83: /*0x142b65540*/\n      sub_142B791F0(a1); /*0x142b65b0a*/\n      break; /*0x142b65b0f*/\n    case 84: /*0x142b65540*/\n      sub_142B792F0(a1); /*0x142b65991*/\n      break; /*0x142b65996*/\n    case 85: /*0x142b65540*/\n      sub_142B79920(a1); /*0x142b655e9*/\n      break; /*0x142b655ee*/\n    case 86: /*0x142b65540*/\n      sub_142B79D60(a1); /*0x142b65e16*/\n      break; /*0x142b65e1b*/\n    case 87: /*0x142b65540*/\n      sub_142B79EA0(a1); /*0x142b656e0*/\n      break; /*0x142b656e5*/\n    case 88: /*0x142b65540*/\n      sub_142B79B40(a1); /*0x142b6599e*/\n      break; /*0x142b659a3*/\n    case 89: /*0x142b65540*/\n      sub_142B79A20(a1); /*0x142b66115*/\n      break; /*0x142b6611a*/\n    case 90: /*0x142b65540*/\n      sub_142B79520(a1); /*0x142b65def*/\n      break; /*0x142b65df4*/\n    case 91: /*0x142b65540*/\n      sub_142B79FC0(a1); /*0x142b65c83*/\n      break; /*0x142b65c88*/\n    case 92: /*0x142b65540*/\n      sub_142B7A3F0(a1); /*0x142b655b8*/\n      break; /*0x142b655bd*/\n    case 93: /*0x142b65540*/\n      sub_142B7A520(a1); /*0x142b65eb2*/\n      break; /*0x142b65eb7*/\n    case 94: /*0x142b65540*/\n      sub_142B7AA80(a1); /*0x142b6566b*/\n      break; /*0x142b65670*/\n    case 95: /*0x142b65540*/\n      sub_142B7AEF0(a1); /*0x142b65d46*/\n      break; /*0x142b65d4b*/\n    case 96: /*0x142b65540*/\n      sub_142B7AB90(a1); /*0x142b655dc*/\n      break; /*0x142b655e1*/\n    case 97: /*0x142b65540*/\n      sub_142B7AC90(a1); /*0x142b656ed*/\n      break; /*0x142b656f2*/\n    case 98: /*0x142b65540*/\n      sub_142B7ADD0(a1); /*0x142b65f68*/\n      break; /*0x142b65f6d*/\n    case 99: /*0x142b65540*/\n      sub_142B7B570(a1); /*0x142b65de2*/\n      break; /*0x142b65de7*/\n    case 100: /*0x142b65540*/\n      sub_142B7B010(a1); /*0x142b65603*/\n      break; /*0x142b65608*/\n    case 101: /*0x142b65540*/\n      sub_142B7B130(a1); /*0x142b66038*/\n      break; /*0x142b6603d*/\n    case 102: /*0x142b65540*/\n      sub_142B7B350(a1); /*0x142b65d05*/\n      break; /*0x142b65d0a*/\n    case 103: /*0x142b65540*/\n      sub_142B7B450(a1); /*0x142b659f9*/\n      break; /*0x142b659fe*/\n    case 104: /*0x142b65540*/\n      sub_142B7B770(a1); /*0x142b660e1*/\n      break; /*0x142b660e6*/\n    case 105: /*0x142b65540*/\n      sub_142B76BB0(a1); /*0x142b65f9c*/\n      break; /*0x142b65fa1*/\n    case 106: /*0x142b65540*/\n      sub_142B7A0D0(a1); /*0x142b660ee*/\n      break; /*0x142b660f3*/\n    case 107: /*0x142b65540*/\n      sub_142B7A1F0(a1); /*0x142b660ba*/\n      break; /*0x142b660bf*/\n    case 108: /*0x142b65540*/\n      sub_142B7A860(a1); /*0x142b658c1*/\n      break; /*0x142b658c6*/\n    case 109: /*0x142b65540*/\n      sub_142B7B890(a1); /*0x142b65950*/\n      break; /*0x142b65955*/\n    case 110: /*0x142b65540*/\n      sub_142B738F0(a1); /*0x142b659ec*/\n      break; /*0x142b659f1*/\n    case 111: /*0x142b65540*/\n      sub_142B73310(a1); /*0x142b65796*/\n      break; /*0x142b6579b*/\n    case 112: /*0x142b65540*/\n      sub_142B7A970(a1); /*0x142b655f6*/\n      break; /*0x142b655fb*/\n    case 113: /*0x142b65540*/\n      sub_142B7BC70(a1); /*0x142b658db*/\n      break; /*0x142b658e0*/\n    case 114: /*0x142b65540*/\n      sub_142B7BB70(a1); /*0x142b65714*/\n      break; /*0x142b65719*/\n    case 115: /*0x142b65540*/\n      sub_142B7B9A0(a1); /*0x142b660ad*/\n      break; /*0x142b660b2*/\n    case 118: /*0x142b65540*/\n      sub_142B73A10(a1); /*0x142b6589a*/\n      break; /*0x142b6589f*/\n    case 119: /*0x142b65540*/\n      sub_142B7C280(a1); /*0x142b65f27*/\n      break; /*0x142b65f2c*/\n    case 121: /*0x142b65540*/\n      sub_142B79410(a1); /*0x142b65fb6*/\n      break; /*0x142b65fbb*/\n    case 122: /*0x142b65540*/\n      sub_142B7C170(a1); /*0x142b65ebf*/\n      break; /*0x142b65ec4*/\n    case 123: /*0x142b65540*/\n      sub_142B73B30(a1); /*0x142b65644*/\n      break; /*0x142b65649*/\n    case 124: /*0x142b65540*/\n      sub_142B73D80(a1); /*0x142b656d3*/\n      break; /*0x142b656d8*/\n    case 125: /*0x142b65540*/\n      sub_142B7C360(a1); /*0x142b65dc8*/\n      break; /*0x142b65dcd*/\n    case 129: /*0x142b65540*/\n      sub_142B71EC0(a1); /*0x142b65d87*/\n      break; /*0x142b65d8c*/\n    case 130: /*0x142b65540*/\n      sub_142B7B240(a1); /*0x142b6605f*/\n      break; /*0x142b66064*/\n    case 131: /*0x142b65540*/\n      sub_142B776F0(a1); /*0x142b65fd0*/\n      break; /*0x142b65fd5*/\n    case 132: /*0x142b65540*/\n      sub_142B79630(a1); /*0x142b65873*/\n      break; /*0x142b65878*/\n    case 133: /*0x142b65540*/\n      sub_142B79800(a1); /*0x142b6606c*/\n      break; /*0x142b66071*/\n    case 135: /*0x142b65540*/\n      sub_142B71FC0(a1); /*0x142b65e8b*/\n      break; /*0x142b65e90*/\n    case 136: /*0x142b65540*/\n      sub_142B720B0(a1); /*0x142b65a54*/\n      break; /*0x142b65a59*/\n    case 137: /*0x142b65540*/\n      sub_142B7C470(a1); /*0x142b65e98*/\n      break; /*0x142b65e9d*/\n    case 138: /*0x142b65540*/\n      sub_142B7C7B0(a1); /*0x142b65b8c*/\n      break; /*0x142b65b91*/\n    case 139: /*0x142b65540*/\n      sub_142B7C990(a1); /*0x142b65f5b*/\n      break; /*0x142b65f60*/\n    case 140: /*0x142b65540*/\n      sub_142B7C580(a1); /*0x142b6569f*/\n      break; /*0x142b656a4*/\n    case 141: /*0x142b65540*/\n      sub_142B7CAA0(a1); /*0x142b65fdd*/\n      break; /*0x142b65fe2*/\n    case 142: /*0x142b65540*/\n      sub_142B7CBA0(a1); /*0x142b656fa*/\n      break; /*0x142b656ff*/\n    case 143: /*0x142b65540*/\n      sub_142B7CDA0(a1); /*0x142b660c7*/\n      break; /*0x142b660cc*/\n    case 144: /*0x142b65540*/\n      sub_142B761F0(a1); /*0x142b65762*/\n      break; /*0x142b65767*/\n    case 145: /*0x142b65540*/\n      sub_142B7CCB0(a1); /*0x142b659df*/\n      break; /*0x142b659e4*/\n    case 146: /*0x142b65540*/\n      sub_142B7CFD0(a1); /*0x142b6588d*/\n      break; /*0x142b65892*/\n    case 147: /*0x142b65540*/\n      sub_142B7D100(a1); /*0x142b6595d*/\n      break; /*0x142b65962*/\n    case 148: /*0x142b65540*/\n      sub_142B7D210(a1); /*0x142b6577c*/\n      break; /*0x142b65781*/\n    case 149: /*0x142b65540*/\n      sub_142B74C70(a1); /*0x142b657bd*/\n      break; /*0x142b657c2*/\n    case 150: /*0x142b65540*/\n      sub_142B7D320(a1); /*0x142b656c6*/\n      break; /*0x142b656cb*/\n    case 151: /*0x142b65540*/\n      sub_142B76A90(a1); /*0x142b65aa2*/\n      break; /*0x142b65aa7*/\n    case 152: /*0x142b65540*/\n      sub_142B7C6A0(a1); /*0x142b65707*/\n      break; /*0x142b6570c*/\n    case 153: /*0x142b65540*/\n      sub_142B71A90(a1); /*0x142b65692*/\n      break; /*0x142b65697*/\n    case 154: /*0x142b65540*/\n      sub_142B71BA0(a1); /*0x142b659d2*/\n      break; /*0x142b659d7*/\n    case 155: /*0x142b65540*/\n      sub_142B7D440(a1); /*0x142b65e57*/\n      break; /*0x142b65e5c*/\n    case 156: /*0x142b65540*/\n      sub_142B7D560(a1); /*0x142b65da1*/\n      break; /*0x142b65da6*/\n    case 157: /*0x142b65540*/\n      sub_142B75030(a1); /*0x142b6584c*/\n      break; /*0x142b65851*/\n    case 158: /*0x142b65540*/\n      sub_142B7D690(a1); /*0x142b6583f*/\n      break; /*0x142b65844*/\n    case 159: /*0x142b65540*/\n      sub_142B78DB0(a1); /*0x142b65d94*/\n      break; /*0x142b65d99*/\n    case 160: /*0x142b65540*/\n      sub_142B7D8D0(a1); /*0x142b65ecc*/\n      break; /*0x142b65ed1*/\n    case 161: /*0x142b65540*/\n      sub_142B7DA00(a1); /*0x142b65ff7*/\n      break; /*0x142b65ffc*/\n    case 162: /*0x142b65540*/\n      sub_142B7DB20(a1); /*0x142b65f4e*/\n      break; /*0x142b65f53*/\n    case 164: /*0x142b65540*/\n      sub_142B7DF80(a1); /*0x142b66079*/\n      break; /*0x142b6607e*/\n    case 165: /*0x142b65540*/\n      sub_142B7DE70(a1); /*0x142b65ef3*/\n      break; /*0x142b65ef8*/\n    case 168: /*0x142b65540*/\n      sub_142B7E290(a1); /*0x142b658a7*/\n      break; /*0x142b658ac*/\n    case 169: /*0x142b65540*/\n      sub_142B7E090(a1); /*0x142b65e30*/\n      break; /*0x142b65e35*/\n    case 170: /*0x142b65540*/\n      sub_142B7E4A0(a1); /*0x142b65721*/\n      break; /*0x142b65726*/\n    case 171: /*0x142b65540*/\n      sub_142B7E390(a1); /*0x142b65f1a*/\n      break; /*0x142b65f1f*/\n    case 172: /*0x142b65540*/\n      sub_142B7E5B0(a1); /*0x142b65832*/\n      break; /*0x142b65837*/\n    case 174: /*0x142b65540*/\n      sub_142B7E850(a1); /*0x142b65825*/\n      break; /*0x142b6582a*/\n    case 175: /*0x142b65540*/\n      sub_142B7E9C0(a1); /*0x142b65fc3*/\n      break; /*0x142b65fc8*/\n    case 176: /*0x142b65540*/\n      sub_142B7A630(a1); /*0x142b6601e*/\n      break; /*0x142b66023*/\n    case 177: /*0x142b65540*/\n      sub_142B7C060(a1); /*0x142b65ea5*/\n      break; /*0x142b65eaa*/\n    case 178: /*0x142b65540*/\n      sub_142B7EAF0(a1); /*0x142b6580b*/\n      break; /*0x142b65810*/\n    case 179: /*0x142b65540*/\n      sub_142B7EE20(a1); /*0x142b65929*/\n      break; /*0x142b6592e*/\n    case 180: /*0x142b65540*/\n      sub_142B7E740(a1); /*0x142b66011*/\n      break; /*0x142b66016*/\n    case 181: /*0x142b65540*/\n      sub_142B7EF20(a1); /*0x142b657e4*/\n      break; /*0x142b657e9*/\n    case 182: /*0x142b65540*/\n      sub_142B7EC00(a1); /*0x142b65859*/\n      break; /*0x142b6585e*/\n    case 183: /*0x142b65540*/\n      sub_142B7DC50(a1); /*0x142b65f41*/\n      break; /*0x142b65f46*/\n    case 184: /*0x142b65540*/\n      sub_142B7F060(a1); /*0x142b659b8*/\n      break; /*0x142b659bd*/\n    case 185: /*0x142b65540*/\n      sub_142B7F170(a1); /*0x142b65fa9*/\n      break; /*0x142b65fae*/\n    case 186: /*0x142b65540*/\n      sub_142B7F280(a1); /*0x142b65a47*/\n      break; /*0x142b65a4c*/\n    case 187: /*0x142b65540*/\n      sub_142B7F390(a1); /*0x142b657a3*/\n      break; /*0x142b657a8*/\n    case 188: /*0x142b65540*/\n      sub_142B7F4B0(a1); /*0x142b65ba6*/\n      break; /*0x142b65bab*/\n    case 189: /*0x142b65540*/\n      sub_142B7ED20(a1); /*0x142b65d7a*/\n      break; /*0x142b65d7f*/\n    case 190: /*0x142b65540*/\n      sub_142B7F5C0(a1); /*0x142b65936*/\n      break; /*0x142b6593b*/\n    case 191: /*0x142b65540*/\n      sub_142B7DD60(a1); /*0x142b65c9d*/\n      break; /*0x142b65ca2*/\n    case 192: /*0x142b65540*/\n      sub_142B7F9C0(a1); /*0x142b65a3a*/\n      break; /*0x142b65a3f*/\n    case 193: /*0x142b65540*/\n      sub_142B7CEC0(a1); /*0x142b65dbb*/\n      break; /*0x142b65dc0*/\n    case 194: /*0x142b65540*/\n      sub_142B7F7F0(a1); /*0x142b65ed9*/\n      break; /*0x142b65ede*/\n    case 195: /*0x142b65540*/\n      sub_142B7F6D0(a1); /*0x142b65e64*/\n      break; /*0x142b65e69*/\n    case 196: /*0x142b65540*/\n      sub_142B7FAD0(a1); /*0x142b65d39*/\n      break; /*0x142b65d3e*/\n    case 198: /*0x142b65540*/\n      sub_142B78B70(a1); /*0x142b65b31*/\n      break; /*0x142b65b36*/\n    case 199: /*0x142b65540*/\n      sub_142B7FBE0(a1); /*0x142b65dd5*/\n      break; /*0x142b65dda*/\n    case 300: /*0x142b65540*/\n      sub_142B78A00(a1); /*0x142b657ca*/\n      break; /*0x142b657cf*/\n    case 302: /*0x142b65540*/\n      sub_142B7FD20(a1); /*0x142b65e09*/\n      break; /*0x142b65e0e*/\n    case 303: /*0x142b65540*/\n      sub_142B7FE60(a1); /*0x142b65f75*/\n      break; /*0x142b65f7a*/\n    case 304: /*0x142b65540*/\n      sub_142B7FF80(a1); /*0x142b658b4*/\n      break; /*0x142b658b9*/\n    case 305: /*0x142b65540*/\n      sub_142B80080(a1); /*0x142b65c76*/\n      break; /*0x142b65c7b*/\n    case 306: /*0x142b65540*/\n      sub_142B7A750(a1); /*0x142b65e4a*/\n      break; /*0x142b65e4f*/\n    case 307: /*0x142b65540*/\n      sub_142B80180(a1); /*0x142b65d2c*/\n      break; /*0x142b65d31*/\n    case 308: /*0x142b65540*/\n      sub_142B805E0(a1); /*0x142b65f34*/\n      break; /*0x142b65f39*/\n    case 309: /*0x142b65540*/\n      sub_142B803C0(a1); /*0x142b65dfc*/\n      break; /*0x142b65e01*/\n    case 310: /*0x142b65540*/\n      sub_142B80700(a1); /*0x142b65c42*/\n      break; /*0x142b65c47*/\n    case 312: /*0x142b65540*/\n      sub_142B80800(a1); /*0x142b65a06*/\n      break; /*0x142b65a0b*/\n    case 313: /*0x142b65540*/\n      sub_142B80CB0(a1); /*0x142b65e3d*/\n      break; /*0x142b65e42*/\n    case 314: /*0x142b65540*/\n      sub_142B80DC0(a1); /*0x142b65a7b*/\n      break; /*0x142b65a80*/\n    case 315: /*0x142b65540*/\n      sub_142B80910(a1); /*0x142b658f5*/\n      break; /*0x142b658fa*/\n    case 316: /*0x142b65540*/\n      sub_142B785A0(a1); /*0x142b65b7f*/\n      break; /*0x142b65b84*/\n    case 317: /*0x142b65540*/\n      sub_142B756C0(a1); /*0x142b65e71*/\n      break; /*0x142b65e76*/\n    case 318: /*0x142b65540*/\n      sub_142B80EE0(a1); /*0x142b65d60*/\n      break; /*0x142b65d65*/\n    case 320: /*0x142b65540*/\n      sub_142B786E0(a1); /*0x142b659ab*/\n      break; /*0x142b659b0*/\n    case 321: /*0x142b65540*/\n      sub_142B788E0(a1); /*0x142b65e7e*/\n      break; /*0x142b65e83*/\n    case 322: /*0x142b65540*/\n      sub_142B763F0(a1); /*0x142b657fe*/\n      break; /*0x142b65803*/\n    case 323: /*0x142b65540*/\n      sub_142B80FF0(a1); /*0x142b65d6d*/\n      break; /*0x142b65d72*/\n    case 325: /*0x142b65540*/\n      sub_142B81100(a1); /*0x142b65cc4*/\n      break; /*0x142b65cc9*/\n    case 326: /*0x142b65540*/\n      sub_142B81210(a1); /*0x142b65bc0*/\n      break; /*0x142b65bc5*/\n    case 327: /*0x142b65540*/\n      sub_142B78CB0(a1); /*0x142b65a95*/\n      break; /*0x142b65a9a*/\n    case 328: /*0x142b65540*/\n      sub_142B80A50(a1); /*0x142b65caa*/\n      break; /*0x142b65caf*/\n    case 329: /*0x142b65540*/\n      sub_142B81330(a1); /*0x142b65d12*/\n      break; /*0x142b65d17*/\n    case 330: /*0x142b65540*/\n      sub_142B814A0(a1); /*0x142b65902*/\n      break; /*0x142b65907*/\n    case 331: /*0x142b65540*/\n      sub_142B816E0(a1); /*0x142b6591c*/\n      break; /*0x142b65921*/\n    case 332: /*0x142b65540*/\n      sub_142B815B0(a1); /*0x142b6590f*/\n      break; /*0x142b65914*/\n    case 333: /*0x142b65540*/\n      sub_142B81900(a1); /*0x142b65984*/\n      break; /*0x142b65989*/\n    case 334: /*0x142b65540*/\n      sub_142B817F0(a1); /*0x142b65a20*/\n      break; /*0x142b65a25*/\n    case 335: /*0x142b65540*/\n      sub_142B81A30(a1); /*0x142b65c69*/\n      break; /*0x142b65c6e*/\n    case 336: /*0x142b65540*/\n      sub_142B81CC0(a1); /*0x142b65b99*/\n      break; /*0x142b65b9e*/\n    case 337: /*0x142b65540*/\n      sub_142B81B30(a1); /*0x142b65c5c*/\n      break; /*0x142b65c61*/\n    case 338: /*0x142b65540*/\n      sub_142B787D0(a1); /*0x142b65cf8*/\n      break; /*0x142b65cfd*/\n    case 339: /*0x142b65540*/\n      sub_142B81ED0(a1); /*0x142b65ceb*/\n      break; /*0x142b65cf0*/\n    case 340: /*0x142b65540*/\n      sub_142B81FE0(a1); /*0x142b65977*/\n      break; /*0x142b6597c*/\n    case 341: /*0x142b65540*/\n      sub_142B80B80(a1); /*0x142b65d53*/\n      break; /*0x142b65d58*/\n    case 342: /*0x142b65540*/\n      sub_142B71880(a1); /*0x142b65ad6*/\n      break; /*0x142b65adb*/\n    case 343: /*0x142b65540*/\n      sub_142B820E0(a1); /*0x142b65ae3*/\n      break; /*0x142b65ae8*/\n    case 344: /*0x142b65540*/\n      sub_142B821F0(a1); /*0x142b65cde*/\n      break; /*0x142b65ce3*/\n    case 345: /*0x142b65540*/\n      sub_142B822E0(a1); /*0x142b65c90*/\n      break; /*0x142b65c95*/\n    case 346: /*0x142b65540*/\n      sub_142B82430(a1); /*0x142b65be7*/\n      break; /*0x142b65bec*/\n    case 347: /*0x142b65540*/\n      sub_142B82560(a1); /*0x142b65bcd*/\n      break; /*0x142b65bd2*/\n    case 348: /*0x142b65540*/\n      sub_142B82660(a1); /*0x142b65cb7*/\n      break; /*0x142b65cbc*/\n    case 349: /*0x142b65540*/\n      sub_142B82E20(a1); /*0x142b65c0e*/\n      break; /*0x142b65c13*/\n    case 350: /*0x142b65540*/\n      sub_142B82F30(a1); /*0x142b65bb3*/\n      break; /*0x142b65bb8*/\n    case 351: /*0x142b65540*/\n      sub_142B802A0(a1); /*0x142b659c5*/\n      break; /*0x142b659ca*/\n    case 352: /*0x142b65540*/\n      sub_142B83050(a1); /*0x142b65afd*/\n      break; /*0x142b65b02*/\n    case 353: /*0x142b65540*/\n      sub_142B83170(a1); /*0x142b65a13*/\n      break; /*0x142b65a18*/\n    case 354: /*0x142b65540*/\n      sub_142B834A0(a1); /*0x142b65bf4*/\n      break; /*0x142b65bf9*/\n    case 355: /*0x142b65540*/\n      sub_142B835B0(a1); /*0x142b65aaf*/\n      break; /*0x142b65ab4*/\n    case 356: /*0x142b65540*/\n      sub_142B832A0(a1); /*0x142b65a6e*/\n      break; /*0x142b65a73*/\n    case 357: /*0x142b65540*/\n      sub_142B7BD80(a1); /*0x142b65c1b*/\n      break; /*0x142b65c20*/\n    case 358: /*0x142b65540*/\n      sub_142B74A70(a1); /*0x142b65abc*/\n      break; /*0x142b65ac1*/\n    case 359: /*0x142b65540*/\n      sub_142B82770(a1); /*0x142b65c35*/\n      break; /*0x142b65c3a*/\n    case 360: /*0x142b65540*/\n      sub_142B829A0(a1); /*0x142b65b3e*/\n      break; /*0x142b65b43*/\n    case 361: /*0x142b65540*/\n      sub_142B7BEA0(a1); /*0x142b65c01*/\n      break; /*0x142b65c06*/\n    case 362: /*0x142b65540*/\n      sub_142B82AB0(a1); /*0x142b65bda*/\n      break; /*0x142b65bdf*/\n    case 363: /*0x142b65540*/\n      sub_142B82BD0(a1); /*0x142b65a88*/\n      break; /*0x142b65a8d*/\n    case 364: /*0x142b65540*/\n      sub_142B833A0(a1); /*0x142b65b24*/\n      break; /*0x142b65b29*/\n    case 365: /*0x142b65540*/\n      sub_142B82CF0(a1); /*0x142b65af0*/\n      break; /*0x142b65af5*/\n    case 366: /*0x142b65540*/\n      sub_142B836D0(a1); /*0x142b65b4b*/\n      break; /*0x142b65b50*/\n    case 367: /*0x142b65540*/\n      sub_142B838B0(a1); /*0x142b65b58*/\n      break; /*0x142b65b5d*/\n    default:\n      *(_OWORD *)a1 = 0; /*0x142b65545*/\n      break; /*0x142b65545*/\n  }\n  return a1; /*0x142b6554b*/\n}",
  "refs": [
    {
      "addr": "0x142b71770",
      "name": "sub_142B71770"
    },
    {
      "addr": "0x142b71980",
      "name": "sub_142B71980"
    },
    {
      "addr": "0x142b71cb0",
      "name": "sub_142B71CB0"
    },
    {
      "addr": "0x142b71dc0",
      "name": "sub_142B71DC0"
    },
    {
      "addr": "0x142b71680",
      "name": "sub_142B71680"
    },
    {
      "addr": "0x142b721e0",
      "name": "sub_142B721E0"
    },
    {
      "addr": "0x142b722d0",
      "name": "sub_142B722D0"
    },
    {
      "addr": "0x142b72470",
      "name": "sub_142B72470"
    },
    {
      "addr": "0x142b726a0",
      "name": "sub_142B726A0"
    },
    {
      "addr": "0x142b72590",
      "name": "sub_142B72590"
    },
    {
      "addr": "0x142b727f0",
      "name": "sub_142B727F0"
    },
    {
      "addr": "0x142b72f80",
      "name": "sub_142B72F80"
    },
    {
      "addr": "0x142b729c0",
      "name": "sub_142B729C0"
    },
    {
      "addr": "0x142b736d0",
      "name": "sub_142B736D0"
    },
    {
      "addr": "0x142b72c50",
      "name": "sub_142B72C50"
    },
    {
      "addr": "0x142b804d0",
      "name": "sub_142B804D0"
    },
    {
      "addr": "0x142b72e80",
      "name": "sub_142B72E80"
    },
    {
      "addr": "0x142b731e0",
      "name": "sub_142B731E0"
    },
    {
      "addr": "0x142b734a0",
      "name": "sub_142B734A0"
    },
    {
      "addr": "0x142b737e0",
      "name": "sub_142B737E0"
    },
    {
      "addr": "0x142b75e80",
      "name": "sub_142B75E80"
    },
    {
      "addr": "0x142b73c70",
      "name": "sub_142B73C70"
    },
    {
      "addr": "0x142b73e90",
      "name": "sub_142B73E90"
    },
    {
      "addr": "0x142b742d0",
      "name": "sub_142B742D0"
    },
    {
      "addr": "0x142b743e0",
      "name": "sub_142B743E0"
    },
    {
      "addr": "0x142b76cc0",
      "name": "sub_142B76CC0"
    },
    {
      "addr": "0x142b75490",
      "name": "sub_142B75490"
    },
    {
      "addr": "0x142b744f0",
      "name": "sub_142B744F0"
    },
    {
      "addr": "0x142b74670",
      "name": "sub_142B74670"
    },
    {
      "addr": "0x142b74840",
      "name": "sub_142B74840"
    },
    {
      "addr": "0x142b73fa0",
      "name": "sub_142B73FA0"
    },
    {
      "addr": "0x142b740a0",
      "name": "sub_142B740A0"
    },
    {
      "addr": "0x142b74950",
      "name": "sub_142B74950"
    },
    {
      "addr": "0x142b74b70",
      "name": "sub_142B74B70"
    },
    {
      "addr": "0x142b74d80",
      "name": "sub_142B74D80"
    },
    {
      "addr": "0x142b74f10",
      "name": "sub_142B74F10"
    },
    {
      "addr": "0x142b75fb0",
      "name": "sub_142B75FB0"
    },
    {
      "addr": "0x142b75140",
      "name": "sub_142B75140"
    },
    {
      "addr": "0x142b75250",
      "name": "sub_142B75250"
    },
    {
      "addr": "0x142b75370",
      "name": "sub_142B75370"
    },
    {
      "addr": "0x142b735c0",
      "name": "sub_142B735C0"
    },
    {
      "addr": "0x142b755a0",
      "name": "sub_142B755A0"
    },
    {
      "addr": "0x142b757d0",
      "name": "sub_142B757D0"
    },
    {
      "addr": "0x142b759f0",
      "name": "sub_142B759F0"
    },
    {
      "addr": "0x142b75b00",
      "name": "sub_142B75B00"
    },
    {
      "addr": "0x142b75c80",
      "name": "sub_142B75C80"
    },
    {
      "addr": "0x142b758e0",
      "name": "sub_142B758E0"
    },
    {
      "addr": "0x142b75d90",
      "name": "sub_142B75D90"
    },
    {
      "addr": "0x142b741b0",
      "name": "sub_142B741B0"
    },
    {
      "addr": "0x142b760e0",
      "name": "sub_142B760E0"
    },
    {
      "addr": "0x142b76550",
      "name": "sub_142B76550"
    },
    {
      "addr": "0x142b76660",
      "name": "sub_142B76660"
    },
    {
      "addr": "0x142b76760",
      "name": "sub_142B76760"
    },
    {
      "addr": "0x142b76870",
      "name": "sub_142B76870"
    },
    {
      "addr": "0x142b76980",
      "name": "sub_142B76980"
    },
    {
      "addr": "0x142b76df0",
      "name": "sub_142B76DF0"
    },
    {
      "addr": "0x142b76f00",
      "name": "sub_142B76F00"
    },
    {
      "addr": "0x142b77000",
      "name": "sub_142B77000"
    },
    {
      "addr": "0x142b771d0",
      "name": "sub_142B771D0"
    },
    {
      "addr": "0x142b774f0",
      "name": "sub_142B774F0"
    },
    {
      "addr": "0x142b77800",
      "name": "sub_142B77800"
    },
    {
      "addr": "0x142b772d0",
      "name": "sub_142B772D0"
    },
    {
      "addr": "0x142b773e0",
      "name": "sub_142B773E0"
    },
    {
      "addr": "0x142b78ec0",
      "name": "sub_142B78EC0"
    },
    {
      "addr": "0x142b78490",
      "name": "sub_142B78490"
    },
    {
      "addr": "0x142b77c00",
      "name": "sub_142B77C00"
    },
    {
      "addr": "0x142b78fd0",
      "name": "sub_142B78FD0"
    },
    {
      "addr": "0x142b77dd0",
      "name": "sub_142B77DD0"
    },
    {
      "addr": "0x142b77f80",
      "name": "sub_142B77F80"
    },
    {
      "addr": "0x142b78250",
      "name": "sub_142B78250"
    },
    {
      "addr": "0x142b780f0",
      "name": "sub_142B780F0"
    },
    {
      "addr": "0x142b77920",
      "name": "sub_142B77920"
    },
    {
      "addr": "0x142b77af0",
      "name": "sub_142B77AF0"
    },
    {
      "addr": "0x142b790d0",
      "name": "sub_142B790D0"
    },
    {
      "addr": "0x142b791f0",
      "name": "sub_142B791F0"
    },
    {
      "addr": "0x142b792f0",
      "name": "sub_142B792F0"
    },
    {
      "addr": "0x142b79920",
      "name": "sub_142B79920"
    },
    {
      "addr": "0x142b79d60",
      "name": "sub_142B79D60"
    },
    {
      "addr": "0x142b79ea0",
      "name": "sub_142B79EA0"
    },
    {
      "addr": "0x142b79b40",
      "name": "sub_142B79B40"
    },
    {
      "addr": "0x142b79a20",
      "name": "sub_142B79A20"
    },
    {
      "addr": "0x142b79520",
      "name": "sub_142B79520"
    },
    {
      "addr": "0x142b79fc0",
      "name": "sub_142B79FC0"
    },
    {
      "addr": "0x142b7a3f0",
      "name": "sub_142B7A3F0"
    },
    {
      "addr": "0x142b7a520",
      "name": "sub_142B7A520"
    },
    {
      "addr": "0x142b7aa80",
      "name": "sub_142B7AA80"
    },
    {
      "addr": "0x142b7aef0",
      "name": "sub_142B7AEF0"
    },
    {
      "addr": "0x142b7ab90",
      "name": "sub_142B7AB90"
    },
    {
      "addr": "0x142b7ac90",
      "name": "sub_142B7AC90"
    },
    {
      "addr": "0x142b7add0",
      "name": "sub_142B7ADD0"
    },
    {
      "addr": "0x142b7b570",
      "name": "sub_142B7B570"
    },
    {
      "addr": "0x142b7b010",
      "name": "sub_142B7B010"
    },
    {
      "addr": "0x142b7b130",
      "name": "sub_142B7B130"
    },
    {
      "addr": "0x142b7b350",
      "name": "sub_142B7B350"
    },
    {
      "addr": "0x142b7b450",
      "name": "sub_142B7B450"
    },
    {
      "addr": "0x142b7b770",
      "name": "sub_142B7B770"
    },
    {
      "addr": "0x142b76bb0",
      "name": "sub_142B76BB0"
    },
    {
      "addr": "0x142b7a0d0",
      "name": "sub_142B7A0D0"
    },
    {
      "addr": "0x142b7a1f0",
      "name": "sub_142B7A1F0"
    },
    {
      "addr": "0x142b7a860",
      "name": "sub_142B7A860"
    },
    {
      "addr": "0x142b7b890",
      "name": "sub_142B7B890"
    },
    {
      "addr": "0x142b738f0",
      "name": "sub_142B738F0"
    },
    {
      "addr": "0x142b73310",
      "name": "sub_142B73310"
    },
    {
      "addr": "0x142b7a970",
      "name": "sub_142B7A970"
    },
    {
      "addr": "0x142b7bc70",
      "name": "sub_142B7BC70"
    },
    {
      "addr": "0x142b7bb70",
      "name": "sub_142B7BB70"
    },
    {
      "addr": "0x142b7b9a0",
      "name": "sub_142B7B9A0"
    },
    {
      "addr": "0x142b73a10",
      "name": "sub_142B73A10"
    },
    {
      "addr": "0x142b7c280",
      "name": "sub_142B7C280"
    },
    {
      "addr": "0x142b79410",
      "name": "sub_142B79410"
    },
    {
      "addr": "0x142b7c170",
      "name": "sub_142B7C170"
    },
    {
      "addr": "0x142b73b30",
      "name": "sub_142B73B30"
    },
    {
      "addr": "0x142b73d80",
      "name": "sub_142B73D80"
    },
    {
      "addr": "0x142b7c360",
      "name": "sub_142B7C360"
    },
    {
      "addr": "0x142b71ec0",
      "name": "sub_142B71EC0"
    },
    {
      "addr": "0x142b7b240",
      "name": "sub_142B7B240"
    },
    {
      "addr": "0x142b776f0",
      "name": "sub_142B776F0"
    },
    {
      "addr": "0x142b79630",
      "name": "sub_142B79630"
    },
    {
      "addr": "0x142b79800",
      "name": "sub_142B79800"
    },
    {
      "addr": "0x142b71fc0",
      "name": "sub_142B71FC0"
    },
    {
      "addr": "0x142b720b0",
      "name": "sub_142B720B0"
    },
    {
      "addr": "0x142b7c470",
      "name": "sub_142B7C470"
    },
    {
      "addr": "0x142b7c7b0",
      "name": "sub_142B7C7B0"
    },
    {
      "addr": "0x142b7c990",
      "name": "sub_142B7C990"
    },
    {
      "addr": "0x142b7c580",
      "name": "sub_142B7C580"
    },
    {
      "addr": "0x142b7caa0",
      "name": "sub_142B7CAA0"
    },
    {
      "addr": "0x142b7cba0",
      "name": "sub_142B7CBA0"
    },
    {
      "addr": "0x142b7cda0",
      "name": "sub_142B7CDA0"
    },
    {
      "addr": "0x142b761f0",
      "name": "sub_142B761F0"
    },
    {
      "addr": "0x142b7ccb0",
      "name": "sub_142B7CCB0"
    },
    {
      "addr": "0x142b7cfd0",
      "name": "sub_142B7CFD0"
    },
    {
      "addr": "0x142b7d100",
      "name": "sub_142B7D100"
    },
    {
      "addr": "0x142b7d210",
      "name": "sub_142B7D210"
    },
    {
      "addr": "0x142b74c70",
      "name": "sub_142B74C70"
    },
    {
      "addr": "0x142b7d320",
      "name": "sub_142B7D320"
    },
    {
      "addr": "0x142b76a90",
      "name": "sub_142B76A90"
    },
    {
      "addr": "0x142b7c6a0",
      "name": "sub_142B7C6A0"
    },
    {
      "addr": "0x142b71a90",
      "name": "sub_142B71A90"
    },
    {
      "addr": "0x142b71ba0",
      "name": "sub_142B71BA0"
    },
    {
      "addr": "0x142b7d440",
      "name": "sub_142B7D440"
    },
    {
      "addr": "0x142b7d560",
      "name": "sub_142B7D560"
    },
    {
      "addr": "0x142b75030",
      "name": "sub_142B75030"
    },
    {
      "addr": "0x142b7d690",
      "name": "sub_142B7D690"
    },
    {
      "addr": "0x142b78db0",
      "name": "sub_142B78DB0"
    },
    {
      "addr": "0x142b7d8d0",
      "name": "sub_142B7D8D0"
    },
    {
      "addr": "0x142b7da00",
      "name": "sub_142B7DA00"
    },
    {
      "addr": "0x142b7db20",
      "name": "sub_142B7DB20"
    },
    {
      "addr": "0x142b7df80",
      "name": "sub_142B7DF80"
    },
    {
      "addr": "0x142b7de70",
      "name": "sub_142B7DE70"
    },
    {
      "addr": "0x142b7e290",
      "name": "sub_142B7E290"
    },
    {
      "addr": "0x142b7e090",
      "name": "sub_142B7E090"
    },
    {
      "addr": "0x142b7e4a0",
      "name": "sub_142B7E4A0"
    },
    {
      "addr": "0x142b7e390",
      "name": "sub_142B7E390"
    },
    {
      "addr": "0x142b7e5b0",
      "name": "sub_142B7E5B0"
    },
    {
      "addr": "0x142b7e850",
      "name": "sub_142B7E850"
    },
    {
      "addr": "0x142b7e9c0",
      "name": "sub_142B7E9C0"
    },
    {
      "addr": "0x142b7a630",
      "name": "sub_142B7A630"
    },
    {
      "addr": "0x142b7c060",
      "name": "sub_142B7C060"
    },
    {
      "addr": "0x142b7eaf0",
      "name": "sub_142B7EAF0"
    },
    {
      "addr": "0x142b7ee20",
      "name": "sub_142B7EE20"
    },
    {
      "addr": "0x142b7e740",
      "name": "sub_142B7E740"
    },
    {
      "addr": "0x142b7ef20",
      "name": "sub_142B7EF20"
    },
    {
      "addr": "0x142b7ec00",
      "name": "sub_142B7EC00"
    },
    {
      "addr": "0x142b7dc50",
      "name": "sub_142B7DC50"
    },
    {
      "addr": "0x142b7f060",
      "name": "sub_142B7F060"
    },
    {
      "addr": "0x142b7f170",
      "name": "sub_142B7F170"
    },
    {
      "addr": "0x142b7f280",
      "name": "sub_142B7F280"
    },
    {
      "addr": "0x142b7f390",
      "name": "sub_142B7F390"
    },
    {
      "addr": "0x142b7f4b0",
      "name": "sub_142B7F4B0"
    },
    {
      "addr": "0x142b7ed20",
      "name": "sub_142B7ED20"
    },
    {
      "addr": "0x142b7f5c0",
      "name": "sub_142B7F5C0"
    },
    {
      "addr": "0x142b7dd60",
      "name": "sub_142B7DD60"
    },
    {
      "addr": "0x142b7f9c0",
      "name": "sub_142B7F9C0"
    },
    {
      "addr": "0x142b7cec0",
      "name": "sub_142B7CEC0"
    },
    {
      "addr": "0x142b7f7f0",
      "name": "sub_142B7F7F0"
    },
    {
      "addr": "0x142b7f6d0",
      "name": "sub_142B7F6D0"
    },
    {
      "addr": "0x142b7fad0",
      "name": "sub_142B7FAD0"
    },
    {
      "addr": "0x142b78b70",
      "name": "sub_142B78B70"
    },
    {
      "addr": "0x142b7fbe0",
      "name": "sub_142B7FBE0"
    },
    {
      "addr": "0x142b78a00",
      "name": "sub_142B78A00"
    },
    {
      "addr": "0x142b7fd20",
      "name": "sub_142B7FD20"
    },
    {
      "addr": "0x142b7fe60",
      "name": "sub_142B7FE60"
    },
    {
      "addr": "0x142b7ff80",
      "name": "sub_142B7FF80"
    },
    {
      "addr": "0x142b80080",
      "name": "sub_142B80080"
    },
    {
      "addr": "0x142b7a750",
      "name": "sub_142B7A750"
    },
    {
      "addr": "0x142b80180",
      "name": "sub_142B80180"
    },
    {
      "addr": "0x142b805e0",
      "name": "sub_142B805E0"
    },
    {
      "addr": "0x142b803c0",
      "name": "sub_142B803C0"
    },
    {
      "addr": "0x142b80700",
      "name": "sub_142B80700"
    },
    {
      "addr": "0x142b80800",
      "name": "sub_142B80800"
    },
    {
      "addr": "0x142b80cb0",
      "name": "sub_142B80CB0"
    },
    {
      "addr": "0x142b80dc0",
      "name": "sub_142B80DC0"
    },
    {
      "addr": "0x142b80910",
      "name": "sub_142B80910"
    },
    {
      "addr": "0x142b785a0",
      "name": "sub_142B785A0"
    },
    {
      "addr": "0x142b756c0",
      "name": "sub_142B756C0"
    },
    {
      "addr": "0x142b80ee0",
      "name": "sub_142B80EE0"
    },
    {
      "addr": "0x142b786e0",
      "name": "sub_142B786E0"
    },
    {
      "addr": "0x142b788e0",
      "name": "sub_142B788E0"
    },
    {
      "addr": "0x142b763f0",
      "name": "sub_142B763F0"
    },
    {
      "addr": "0x142b80ff0",
      "name": "sub_142B80FF0"
    },
    {
      "addr": "0x142b81100",
      "name": "sub_142B81100"
    },
    {
      "addr": "0x142b81210",
      "name": "sub_142B81210"
    },
    {
      "addr": "0x142b78cb0",
      "name": "sub_142B78CB0"
    },
    {
      "addr": "0x142b80a50",
      "name": "sub_142B80A50"
    },
    {
      "addr": "0x142b81330",
      "name": "sub_142B81330"
    },
    {
      "addr": "0x142b814a0",
      "name": "sub_142B814A0"
    },
    {
      "addr": "0x142b816e0",
      "name": "sub_142B816E0"
    },
    {
      "addr": "0x142b815b0",
      "name": "sub_142B815B0"
    },
    {
      "addr": "0x142b81900",
      "name": "sub_142B81900"
    },
    {
      "addr": "0x142b817f0",
      "name": "sub_142B817F0"
    },
    {
      "addr": "0x142b81a30",
      "name": "sub_142B81A30"
    },
    {
      "addr": "0x142b81cc0",
      "name": "sub_142B81CC0"
    },
    {
      "addr": "0x142b81b30",
      "name": "sub_142B81B30"
    },
    {
      "addr": "0x142b787d0",
      "name": "sub_142B787D0"
    },
    {
      "addr": "0x142b81ed0",
      "name": "sub_142B81ED0"
    },
    {
      "addr": "0x142b81fe0",
      "name": "sub_142B81FE0"
    },
    {
      "addr": "0x142b80b80",
      "name": "sub_142B80B80"
    },
    {
      "addr": "0x142b71880",
      "name": "sub_142B71880"
    },
    {
      "addr": "0x142b820e0",
      "name": "sub_142B820E0"
    },
    {
      "addr": "0x142b821f0",
      "name": "sub_142B821F0"
    },
    {
      "addr": "0x142b822e0",
      "name": "sub_142B822E0"
    },
    {
      "addr": "0x142b82430",
      "name": "sub_142B82430"
    },
    {
      "addr": "0x142b82560",
      "name": "sub_142B82560"
    },
    {
      "addr": "0x142b82660",
      "name": "sub_142B82660"
    },
    {
      "addr": "0x142b82e20",
      "name": "sub_142B82E20"
    },
    {
      "addr": "0x142b82f30",
      "name": "sub_142B82F30"
    },
    {
      "addr": "0x142b802a0",
      "name": "sub_142B802A0"
    },
    {
      "addr": "0x142b83050",
      "name": "sub_142B83050"
    },
    {
      "addr": "0x142b83170",
      "name": "sub_142B83170"
    },
    {
      "addr": "0x142b834a0",
      "name": "sub_142B834A0"
    },
    {
      "addr": "0x142b835b0",
      "name": "sub_142B835B0"
    },
    {
      "addr": "0x142b832a0",
      "name": "sub_142B832A0"
    },
    {
      "addr": "0x142b7bd80",
      "name": "sub_142B7BD80"
    },
    {
      "addr": "0x142b74a70",
      "name": "sub_142B74A70"
    },
    {
      "addr": "0x142b82770",
      "name": "sub_142B82770"
    },
    {
      "addr": "0x142b829a0",
      "name": "sub_142B829A0"
    },
    {
      "addr": "0x142b7bea0",
      "name": "sub_142B7BEA0"
    },
    {
      "addr": "0x142b82ab0",
      "name": "sub_142B82AB0"
    },
    {
      "addr": "0x142b82bd0",
      "name": "sub_142B82BD0"
    },
    {
      "addr": "0x142b833a0",
      "name": "sub_142B833A0"
    },
    {
      "addr": "0x142b82cf0",
      "name": "sub_142B82CF0"
    },
    {
      "addr": "0x142b836d0",
      "name": "sub_142B836D0"
    },
    {
      "addr": "0x142b838b0",
      "name": "sub_142B838B0"
    }
  ]
}
```
