# Map server: pacotes Cliente → Servidor (CZ)

> Gerado por `docs/client-map/tools/gen_map_catalog.sh` a partir de `src/map/clif_packetdb.hpp` + `src/map/clif_shuffle.hpp` com **PACKETVER=20211103** (valor padrão em `src/config/packets.hpp:16`).
> Regra do rAthena: a **última** definição de um opcode vence (`packetdb_addpacket`, `src/map/clif.cpp:25806`).
> `Tam` = tamanho fixo em bytes; `-1` = tamanho variável (bytes 2..3 = comprimento total).
> `Handler` aponta para a função que processa o pacote em `src/map/clif.cpp` (número da linha).

Opcodes **preferidos** (os que um cliente desta versão usa): **287**. Além deles o servidor ainda aceita **117** aliases herdados de versões antigas (lista no final; não use no Unity).

| Categoria | Qtde |
|---|---|
| Conexão/Sessão | 11 |
| GM/Admin | 15 |
| Movimento/Unidades no mapa | 3 |
| Chat/Mensagens | 18 |
| Status/Personagem/Quest/Pet | 18 |
| Itens/Inventário/Equip/Cart | 49 |
| Combate/Skills/Homun/Merc | 14 |
| NPC/Loja/Script | 56 |
| Grupo/Guilda/Social/Troca | 59 |
| Armazém/Correio/Banco/Leilão | 30 |
| Outros | 14 |

## Conexão/Sessão

| Opcode | Tam | Nome | Handler (clif.cpp:linha) | Definido em | Status Unity |
|---|---|---|---|---|---|
| `0x007D` | 2 | — | `clif_parse_LoadEndAck` :10747 | `clif_packetdb.hpp:32` | ☐ |
| `0x00B2` | 3 | — | `clif_parse_Restart` :11838 | `clif_packetdb.hpp:61` | ☐ |
| `0x00C1` | 2 | — | `clif_parse_HowManyConnections` :11688 | `clif_packetdb.hpp:67` | ☐ |
| `0x018A` | 4 | — | `clif_parse_QuitGame` :11449 | `clif_packetdb.hpp:177` | ☐ |
| `0x0360` | 6 | CZ_REQUEST_TIME2 | `clif_parse_TickSend` :11202 | `clif_shuffle.hpp:4730` | ☐ |
| `0x0436` | 23 | CZ_ENTER2 | `clif_parse_WantToConnection` :10646 | `clif_shuffle.hpp:4745` | ☐ |
| `0x08DD` | 27 | — | `clif_parse_dull` | `clif_packetdb.hpp:1531` | ☐ |
| `0x09E9` | 2 | — | `clif_parse_dull` | `clif_packetdb.hpp:1741` | ☐ |
| `0x0B1C` | 2 | CZ_PING_LIVE | `clif_parse_dull` | `clif_packetdb.hpp:1944` | ☐ |
| `0x0B4C` | 2 | — | `clif_parse_dull` | `clif_packetdb.hpp:1966` | ☐ |
| `0x0B93` | 12 | — | `clif_parse_dull` | `clif_packetdb.hpp:2004` | ☐ |

## GM/Admin

| Opcode | Tam | Nome | Handler (clif.cpp:linha) | Definido em | Status Unity |
|---|---|---|---|---|---|
| `0x00CC` | 6 | — | `clif_parse_GMKick` :14779 | `clif_packetdb.hpp:75` | ☐ |
| `0x00CE` | 2 | — | `clif_parse_GMKickAll` :14836 | `clif_packetdb.hpp:77` | ☐ |
| `0x0149` | 9 | — | `clif_parse_GMReqNoChat` :15034 | `clif_packetdb.hpp:138` | ☐ |
| `0x0198` | 8 | — | `clif_parse_GMChangeMapType` :15111 | `clif_packetdb.hpp:184` | ☐ |
| `0x019D` | 6 | — | `clif_parse_GMHide` :15006 | `clif_packetdb.hpp:188` | ☐ |
| `0x01BB` | 26 | — | `clif_parse_GMShift` :14850 | `clif_packetdb.hpp:209` | ☐ |
| `0x01BD` | 26 | — | `clif_parse_GMRecall` :14887 | `clif_packetdb.hpp:211` | ☐ |
| `0x01DF` | 6 | — | `clif_parse_GMReqAccountName` :15092 | `clif_packetdb.hpp:962` | ☐ |
| `0x0212` | 26 | — | `clif_parse_GMRc` :15066 | `clif_packetdb.hpp:335` | ☐ |
| `0x0213` | 26 | — | `clif_parse_Check` :15835 | `clif_packetdb.hpp:336` | ☐ |
| `0x07F5` | 6 | — | `clif_parse_GMFullStrip` :20520 | `clif_packetdb.hpp:1286` | ☐ |
| `0x0842` | 6 | — | `clif_parse_GMRecall2` :14903 | `clif_packetdb.hpp:1369` | ☐ |
| `0x0843` | 6 | — | `clif_parse_GMRemove2` :14866 | `clif_packetdb.hpp:1370` | ☐ |
| `0x09CE` | 102 | — | `clif_parse_GM_Item_Monster` :14930 | `clif_packetdb.hpp:1675` | ☐ |
| `0x0A88` | 2 | CZ_CMD_RESETCOOLTIME | `clif_parse_gm_resetcooltime` :15017 | `clif_packetdb.hpp:1839` | ☐ |

## Movimento/Unidades no mapa

| Opcode | Tam | Nome | Handler (clif.cpp:linha) | Definido em | Status Unity |
|---|---|---|---|---|---|
| `0x0140` | 22 | CZ_MOVETO_MAP | `clif_parse_MapMove` :11550 | `clif_packetdb.hpp:133` | ☐ |
| `0x0361` | 5 | CZ_CHANGE_DIRECTION2 | `clif_parse_ChangeDir` :11608 | `clif_shuffle.hpp:4731` | ☐ |
| `0x0A77` | 15 | — | `clif_parse_camerainfo` :22218 | `clif_packetdb.hpp:1824` | ☐ |

## Chat/Mensagens

| Opcode | Tam | Nome | Handler (clif.cpp:linha) | Definido em | Status Unity |
|---|---|---|---|---|---|
| `0x0096` | -1 | — | `clif_parse_WisMessage` :11860 | `clif_packetdb.hpp:46` | ☐ |
| `0x0099` | -1 | CZ_BROADCAST | `clif_parse_Broadcast` :11982 | `clif_packetdb.hpp:47` | ☐ |
| `0x00BF` | 3 | CZ_REQ_EMOTION | `clif_parse_Emotion` :11624 | `clif_packetdb.hpp:66` | ☐ |
| `0x00CF` | 27 | — | `clif_parse_PMIgnore` :15135 | `clif_packetdb.hpp:78` | ☐ |
| `0x00D0` | 3 | CZ_SETTING_WHISPER_STATE | `clif_parse_PMIgnoreAll` :15189 | `clif_packetdb.hpp:79` | ☐ |
| `0x00D3` | 2 | — | `clif_parse_PMIgnoreList` :15241 | `clif_packetdb.hpp:80` | ☐ |
| `0x00D5` | -1 | CZ_CREATE_CHATROOM | `clif_parse_CreateChatRoom` :12368 | `clif_packetdb.hpp:81` | ☐ |
| `0x00D9` | 14 | CZ_REQ_ENTER_ROOM | `clif_parse_ChatAddMember` :12412 | `clif_packetdb.hpp:82` | ☐ |
| `0x00DE` | -1 | CZ_CHANGE_CHATROOM | `clif_parse_ChatRoomStatusChange` :12428 | `clif_packetdb.hpp:83` | ☐ |
| `0x00E0` | 30 | — | `clif_parse_ChangeChatOwner` :12455 | `clif_packetdb.hpp:84` | ☐ |
| `0x00E2` | 26 | — | `clif_parse_KickFromChat` :12464 | `clif_packetdb.hpp:85` | ☐ |
| `0x00E3` | 2 | — | `clif_parse_ChatLeave` :12472 | `clif_packetdb.hpp:86` | ☐ |
| `0x00F3` | -1 | CZ_REQUEST_CHAT | `clif_parse_GlobalMessage` :11510 | `clif_packetdb.hpp:497` | ☐ |
| `0x019C` | -1 | CZ_LOCALBROADCAST | `clif_parse_LocalBroadcast` :13596 | `clif_packetdb.hpp:187` | ☐ |
| `0x01A9` | 6 | — | `clif_parse_SendEmotion` :14760 | `clif_packetdb.hpp:196` | ☐ |
| `0x0367` | 31 | CZ_USE_SKILL_TOGROUND_WITHTALKBOX2 | `clif_parse_UseSkillToPosMoreInfo` :13128 | `clif_shuffle.hpp:4738` | ☐ |
| `0x0B14` | 2 | CZ_REQ_OPEN_MSGBOX_EXTEND_BODYITEM_SIZE | `clif_parse_inventory_expansion_request` :23052 | `clif_packetdb.hpp:1933` | ☐ |
| `0x0B19` | 2 | CZ_CLOSE_MSGBOX_EXTEND_BODYITEM_SIZE | `clif_parse_inventory_expansion_reject` :23189 | `clif_packetdb.hpp:1935` | ☐ |

## Status/Personagem/Quest/Pet

| Opcode | Tam | Nome | Handler (clif.cpp:linha) | Definido em | Status Unity |
|---|---|---|---|---|---|
| `0x00BB` | 5 | — | `clif_parse_StatusUp` :12722 | `clif_packetdb.hpp:65` | ☐ |
| `0x011D` | 2 | — | `clif_parse_RequestMemo` :13185 | `clif_packetdb.hpp:118` | ☐ |
| `0x019F` | 6 | — | `clif_parse_CatchPet` :14720 | `clif_packetdb.hpp:189` | ☐ |
| `0x01A1` | 3 | — | `clif_parse_PetMenu` :14713 | `clif_packetdb.hpp:190` | ☐ |
| `0x01A5` | 26 | — | `clif_parse_ChangePetName` :14769 | `clif_packetdb.hpp:192` | ☐ |
| `0x021D` | 6 | CZ_LESSEFFECT | `clif_parse_LessEffect` :19038 | `clif_packetdb.hpp:448` | ☐ |
| `0x02B6` | 7 | CZ_ACTIVE_QUEST | `clif_parse_questStateAck` :18155 | `clif_packetdb.hpp:930` | ☐ |
| `0x02D8` | 10 | CZ_CONFIG | `clif_parse_configuration` :17726 | `clif_packetdb.hpp:919` | ☐ |
| `0x035F` | 5 | CZ_REQUEST_MOVE2 | `clif_parse_WalkToXY` :11378 | `clif_shuffle.hpp:4729` | ☐ |
| `0x0368` | 6 | CZ_REQNAME2 | `clif_parse_GetCharNameRequest` :11470 | `clif_shuffle.hpp:4742` | ☐ |
| `0x0369` | 6 | CZ_REQNAME_BYGID2 | `clif_parse_SolveCharName` :13552 | `clif_shuffle.hpp:4743` | ☐ |
| `0x09FB` | -1 | CZ_PET_EVOLUTION | `clif_parse_pet_evolution` :21920 | `clif_packetdb.hpp:1701` | ☐ |
| `0x0A25` | 6 | — | `clif_parse_AchievementCheckReward` :21895 | `clif_packetdb.hpp:1768` | ☐ |
| `0x0A49` | 22 | — | `clif_parse_private_airship_request` :22077 | `clif_packetdb.hpp:1912` | ☐ |
| `0x0AEF` | 2 | — | `clif_parse_attendance_request` :22032 | `clif_packetdb.hpp:1907` | ☐ |
| `0x0B21` | 13 | CZ_SHORTCUT_KEY_CHANGE | `clif_parse_Hotkey` :11265 | `clif_packetdb.hpp:1957` | ☐ |
| `0x0B22` | 5 | — | `clif_parse_HotkeyRowShift` :11247 | `clif_packetdb.hpp:1958` | ☐ |
| `0x0B24` | 6 | CZ_ADVANCED_STATUS_CHANGE | `clif_parse_traitstatus_up` :12740 | `clif_packetdb.hpp:1985` | ☐ |

## Itens/Inventário/Equip/Cart

| Opcode | Tam | Nome | Handler (clif.cpp:linha) | Definido em | Status Unity |
|---|---|---|---|---|---|
| `0x00AB` | 4 | — | `clif_parse_UnequipItem` :12165 | `clif_packetdb.hpp:59` | ☐ |
| `0x0126` | 8 | CZ_MOVE_ITEM_FROM_BODY_TO_CART | `clif_parse_PutItemToCart` :12589 | `clif_packetdb.hpp:122` | ☐ |
| `0x0127` | 8 | CZ_MOVE_ITEM_FROM_CART_TO_BODY | `clif_parse_GetItemFromCart` :12603 | `clif_packetdb.hpp:123` | ☐ |
| `0x0178` | 4 | CZ_REQ_ITEMIDENTIFY | `clif_parse_ItemIdentify` :13428 | `clif_packetdb.hpp:167` | ☐ |
| `0x017A` | 4 | CZ_REQ_ITEMCOMPOSITION_LIST | `clif_parse_UseCard` :13505 | `clif_packetdb.hpp:168` | ☐ |
| `0x017C` | 6 | CZ_REQ_ITEMCOMPOSITION | `clif_parse_InsertCard` :13523 | `clif_packetdb.hpp:170` | ☐ |
| `0x018E` | 18 | CZ_REQMAKINGITEM | `clif_parse_ProduceMix` :13194 | `clif_packetdb.hpp:179` | ☐ |
| `0x01A7` | 4 | — | `clif_parse_SelectEgg` :14727 | `clif_packetdb.hpp:194` | ☐ |
| `0x01AE` | 6 | CZ_REQ_MAKINGARROW | `clif_parse_SelectArrow` :13454 | `clif_packetdb.hpp:199` | ☐ |
| `0x01AF` | 4 | — | `clif_parse_ChangeCart` :12680 | `clif_packetdb.hpp:200` | ☐ |
| `0x0222` | 6 | — | `clif_parse_WeaponRefine` :13293 | `clif_packetdb.hpp:471` | ☐ |
| `0x025B` | 8 | CZ_REQ_MAKINGITEM | `clif_parse_Cooking` :13236 | `clif_packetdb.hpp:695` | ☐ |
| `0x02D6` | 6 | — | `clif_parse_ViewPlayerEquip` :17703 | `clif_packetdb.hpp:918` | ☐ |
| `0x0362` | 6 | CZ_ITEM_PICKUP2 | `clif_parse_TakeItem` :12005 | `clif_shuffle.hpp:4732` | ☐ |
| `0x0363` | 6 | CZ_ITEM_THROW2 | `clif_parse_DropItem` :12041 | `clif_shuffle.hpp:4733` | ☐ |
| `0x0439` | 8 | CZ_USE_ITEM2 | `clif_parse_UseItem` :12079 | `clif_packetdb.hpp:1482` | ☐ |
| `0x07E4` | -1 | CZ_ITEMLISTWIN_RES | `clif_parse_ItemListWindowSelected` :19047 | `clif_shuffle.hpp:4751` | ☐ |
| `0x0907` | 5 | CZ_INVENTORY_TAB | `clif_parse_MoveItem` :19894 | `clif_packetdb.hpp:1524` | ☐ |
| `0x096E` | -1 | CZ_REQ_MERGE_ITEM | `clif_parse_merge_item_req` :21244 | `clif_packetdb.hpp:1541` | ☐ |
| `0x0974` | 2 | — | `clif_parse_merge_item_cancel` :21336 | `clif_packetdb.hpp:1664` | ☐ |
| `0x0980` | 7 | — | `clif_parse_SelectCart` :12659 | `clif_packetdb.hpp:1790` | ☐ |
| `0x0998` | 8 | CZ_REQ_WEAR_EQUIP | `clif_parse_EquipItem` :12112 | `clif_packetdb.hpp:58` | ☐ |
| `0x0A35` | 4 | — | `clif_parse_Oneclick_Itemidentify` :21436 | `clif_packetdb.hpp:1764` | ☐ |
| `0x0A4F` | -1 | CZ_REQ_RANDOM_COMBINE_ITEM | `clif_parse_laphine_synthesis` :23598 | `clif_packetdb.hpp:1835` | ☐ |
| `0x0A70` | 2 | CZ_RANDOM_COMBINE_ITEM_UI_CLOSE | `clif_parse_laphine_synthesis_close` :23573 | `clif_packetdb.hpp:1834` | ☐ |
| `0x0A97` | 8 | — | `clif_parse_equipswitch_add` :22313 | `clif_packetdb.hpp:1856` | ☐ |
| `0x0A99` | 4 | — | `clif_parse_equipswitch_remove` :22273 | `clif_packetdb.hpp:1875` | ☐ |
| `0x0A9C` | 2 | — | `clif_parse_equipswitch_request` :22354 | `clif_packetdb.hpp:1861` | ☐ |
| `0x0AA1` | 4 | CZ_REFINING_SELECT_ITEM | `clif_parse_refineui_add` :22622 | `clif_packetdb.hpp:1844` | ☐ |
| `0x0AA3` | 9 | CZ_REQ_REFINING | `clif_parse_refineui_refine` :22647 | `clif_packetdb.hpp:1845` | ☐ |
| `0x0AA4` | 2 | CZ_CLOSE_REFINING_UI | `clif_parse_refineui_close` :22541 | `clif_packetdb.hpp:1846` | ☐ |
| `0x0AB5` | 2 | CZ_RANDOM_UPGRADE_ITEM_UI_CLOSE | `clif_parse_laphine_upgrade_close` :23728 | `clif_packetdb.hpp:1880` | ☐ |
| `0x0AB6` | 8 | CZ_REQ_RANDOM_UPGRADE_ITEM | `clif_parse_laphine_upgrade` :23769 | `clif_packetdb.hpp:1881` | ☐ |
| `0x0ACE` | 4 | — | `clif_parse_equipswitch_request_single` :22389 | `clif_packetdb.hpp:1876` | ☐ |
| `0x0AE8` | 2 | — | `clif_parse_changedress` :21953 | `clif_packetdb.hpp:1896` | ☐ |
| `0x0B16` | 2 | CZ_REQ_EXTEND_BODYITEM_SIZE | `clif_parse_inventory_expansion_confirm` :23138 | `clif_packetdb.hpp:1934` | ☐ |
| `0x0B35` | 3 | CZ_UNINSTALLATION | `clif_parse_RemoveOption` :12622 | `clif_packetdb.hpp:1962` | ☐ |
| `0x0B59` | 4 | CZ_GRADE_ENCHANT_SELECT_EQUIPMENT | `clif_parse_enchantgrade_add` :23963 | `clif_packetdb.hpp:1986` | ☐ |
| `0x0B5B` | 14 | CZ_GRADE_ENCHANT_REQUEST | `clif_parse_enchantgrade_start` :24057 | `clif_packetdb.hpp:1987` | ☐ |
| `0x0B5C` | 2 | CZ_GRADE_ENCHANT_CLOSE_UI | `clif_parse_enchantgrade_close` :24243 | `clif_packetdb.hpp:1988` | ☐ |
| `0x0B66` | 26 | CZ_REQ_ITEMREPAIR2 | `clif_parse_RepairItem` :13266 | `clif_packetdb.hpp:1976` | ☐ |
| `0x0B90` | 2 | CZ_CLOSE_REFORM_UI | `clif_parse_item_reform_close` :24321 | `clif_packetdb.hpp:2008` | ☐ |
| `0x0B91` | 8 | CZ_ITEM_REFORM | `clif_parse_item_reform_start` :24344 | `clif_packetdb.hpp:2009` | ☐ |
| `0x0B9B` | 12 | CZ_REQUEST_RANDOM_ENCHANT | `clif_parse_enchantwindow_general` :24574 | `clif_packetdb.hpp:1993` | ☐ |
| `0x0B9C` | 16 | CZ_REQUEST_PERFECT_ENCHANT | `clif_parse_enchantwindow_perfect` :24703 | `clif_packetdb.hpp:1994` | ☐ |
| `0x0B9D` | 14 | CZ_REQUEST_UPGRADE_ENCHANT | `clif_parse_enchantwindow_upgrade` :24803 | `clif_packetdb.hpp:1995` | ☐ |
| `0x0B9E` | 12 | CZ_REQUEST_RESET_ENCHANT | `clif_parse_enchantwindow_reset` :24900 | `clif_packetdb.hpp:1996` | ☐ |
| `0x0BA0` | 2 | CZ_CLOSE_UI_ENCHANT | `clif_parse_enchantwindow_close` :25018 | `clif_packetdb.hpp:1997` | ☐ |
| `0x0BAD` | 2 | CZ_REQ_TAKEOFF_EQUIP_ALL | `clif_parse_unequipall` :22818 | `clif_packetdb.hpp:2003` | ☐ |

## Combate/Skills/Homun/Merc

| Opcode | Tam | Nome | Handler (clif.cpp:linha) | Definido em | Status Unity |
|---|---|---|---|---|---|
| `0x0112` | 4 | — | `clif_parse_SkillUp` :12756 | `clif_packetdb.hpp:110` | ☐ |
| `0x011B` | 20 | CZ_SELECT_WARPPOINT | `clif_parse_UseSkillMap` :13153 | `clif_packetdb.hpp:117` | ☐ |
| `0x01CE` | 6 | CZ_SELECTAUTOSPELL | `clif_parse_AutoSpell` :13489 | `clif_packetdb.hpp:222` | ☐ |
| `0x01ED` | 2 | — | `clif_parse_NoviceExplosionSpirits` :15282 | `clif_packetdb.hpp:245` | ☐ |
| `0x022D` | 5 | — | `clif_parse_HomMenu` :15771 | `clif_shuffle.hpp:4725` | ☐ |
| `0x0231` | 26 | — | `clif_parse_ChangeHomunculusName` :15691 | `clif_packetdb.hpp:566` | ☐ |
| `0x0233` | 11 | — | `clif_parse_HomAttack` :15745 | `clif_packetdb.hpp:524` | ☐ |
| `0x0234` | 6 | — | `clif_parse_HomMoveToMaster` :15698 | `clif_packetdb.hpp:525` | ☐ |
| `0x0366` | 10 | CZ_USE_SKILL_TOGROUND2 | `clif_parse_UseSkillToPos` :13099 | `clif_shuffle.hpp:4736` | ☐ |
| `0x0437` | 7 | CZ_REQUEST_ACT2 | `clif_parse_ActionRequest` :11817 | `clif_shuffle.hpp:4749` | ☐ |
| `0x0438` | 10 | CZ_USE_SKILL2 | `clif_parse_UseSkillToId` :12992 | `clif_shuffle.hpp:4750` | ☐ |
| `0x0443` | 8 | CZ_SKILL_SELECT_RESPONSE | `clif_parse_SkillSelectMenu` :19846 | `clif_packetdb.hpp:1162` | ☐ |
| `0x0B10` | 10 | CZ_USE_SKILL_START | `clif_parse_StartUseSkillToId` :22428 | `clif_packetdb.hpp:1928` | ☐ |
| `0x0B11` | 4 | CZ_USE_SKILL_END | `clif_parse_StopUseSkillToId` :22451 | `clif_packetdb.hpp:1929` | ☐ |

## NPC/Loja/Script

| Opcode | Tam | Nome | Handler (clif.cpp:linha) | Definido em | Status Unity |
|---|---|---|---|---|---|
| `0x0090` | 7 | CZ_CONTACTNPC | `clif_parse_NpcClicked` :12199 | `clif_packetdb.hpp:43` | ☐ |
| `0x00B8` | 7 | — | `clif_parse_NpcSelectMenu` :13318 | `clif_packetdb.hpp:62` | ☐ |
| `0x00B9` | 6 | — | `clif_parse_NpcNextClicked` :13347 | `clif_packetdb.hpp:63` | ☐ |
| `0x00C5` | 7 | CZ_ACK_SELECT_DEALTYPE | `clif_parse_NpcBuySellSelected` :12259 | `clif_packetdb.hpp:69` | ☐ |
| `0x00C8` | -1 | CZ_PC_PURCHASE_ITEMLIST | `clif_parse_NpcBuyListSend` :12298 | `clif_packetdb.hpp:71` | ☐ |
| `0x00C9` | -1 | CZ_PC_SELL_ITEMLIST | `clif_parse_NpcSellListSend` :12346 | `clif_packetdb.hpp:72` | ☐ |
| `0x012E` | 2 | — | `clif_parse_CloseVending` :14164 | `clif_packetdb.hpp:127` | ☐ |
| `0x0130` | 6 | — | `clif_parse_VendingListReq` :14172 | `clif_packetdb.hpp:129` | ☐ |
| `0x0134` | -1 | CZ_PC_PURCHASE_ITEMLIST_FROMMC | `clif_parse_PurchaseReq` :14183 | `clif_packetdb.hpp:130` | ☐ |
| `0x0143` | 10 | CZ_INPUT_EDITDLG | `clif_parse_NpcAmountInput` :13359 | `clif_packetdb.hpp:134` | ☐ |
| `0x0146` | 6 | CZ_CLOSE_DIALOG | `clif_parse_NpcCloseClicked` :13405 | `clif_packetdb.hpp:136` | ☐ |
| `0x01B2` | -1 | CZ_REQ_OPENSTORE2 | `clif_parse_OpenVending` :14213 | `clif_packetdb.hpp:203` | ☐ |
| `0x01D5` | -1 | CZ_INPUT_EDITDLGSTR | `clif_parse_NpcStringInput` :13378 | `clif_packetdb.hpp:225` | ☐ |
| `0x0232` | 9 | CZ_REQUEST_MOVENPC | `clif_parse_HomMoveTo` :15718 | `clif_packetdb.hpp:523` | ☐ |
| `0x0288` | -1 | CZ_PC_BUY_CASH_POINT_ITEM | `clif_parse_npccashshop_buy` :17507 | `clif_packetdb.hpp:1477` | ☐ |
| `0x02F1` | 2 | CZ_PROGRESS | `clif_parse_progressbar` :11322 | `clif_packetdb.hpp:974` | ☐ |
| `0x0801` | -1 | CZ_PC_PURCHASE_ITEMLIST_FROMMC2 | `clif_parse_PurchaseReq2` :14195 | `clif_packetdb.hpp:1325` | ☐ |
| `0x0811` | -1 | CZ_REQ_OPEN_BUYING_STORE | `clif_parse_ReqOpenBuyingStore` :19164 | `clif_shuffle.hpp:4754` | ☐ |
| `0x0815` | 2 | — | `clif_parse_ReqCloseBuyingStore` :19270 | `clif_shuffle.hpp:4755` | ☐ |
| `0x0817` | 6 | — | `clif_parse_ReqClickBuyingStore` :19300 | `clif_shuffle.hpp:4756` | ☐ |
| `0x0835` | -1 | CZ_SEARCH_STORE_INFO | `clif_parse_SearchStoreInfo` :19448 | `clif_shuffle.hpp:4758` | ☐ |
| `0x0838` | 2 | CZ_SEARCH_STORE_INFO_NEXT_PAGE | `clif_parse_SearchStoreInfoNextPage` :19582 | `clif_shuffle.hpp:4759` | ☐ |
| `0x083B` | 2 | CZ_CLOSE_SEARCH_STORE_INFO | `clif_parse_CloseSearchStoreInfo` :19612 | `clif_packetdb.hpp:1358` | ☐ |
| `0x083C` | 14 | CZ_SSILIST_ITEM_CLICK | `clif_parse_SearchStoreInfoListItemClick` :19622 | `clif_shuffle.hpp:4760` | ☐ |
| `0x0846` | 4 | CZ_REQ_SE_CASH_TAB_CODE | `clif_parse_CashShopReqTab` :17300 | `clif_packetdb.hpp:1374` | ☐ |
| `0x0848` | -1 | CZ_SE_PC_BUY_CASHITEM_LIST | `clif_parse_cashshop_buy` :17548 | `clif_packetdb.hpp:1545` | ☐ |
| `0x084A` | 2 | — | `clif_parse_cashshop_close` :17290 | `clif_packetdb.hpp:1611` | ☐ |
| `0x08C9` | 2 | — | `clif_parse_cashshop_list_request` :17398 | `clif_packetdb.hpp:1627` | ☐ |
| `0x09AC` | -1 | CZ_REQ_CASH_BARGAIN_SALE_ITEM_INFO | `clif_parse_sale_search` :21715 | `clif_packetdb.hpp:1684` | ☐ |
| `0x09B0` | 10 | CZ_REQ_REMOVE_BARGAIN_SALE_ITEM | `clif_parse_sale_remove` :21794 | `clif_packetdb.hpp:1687` | ☐ |
| `0x09B4` | 6 | CZ_OPEN_BARGAIN_SALE_TOOL | `clif_parse_sale_open` :21641 | `clif_packetdb.hpp:1689` | ☐ |
| `0x09BC` | 6 | CZ_CLOSE_BARGAIN_SALE_TOOL | `clif_parse_sale_close` :21679 | `clif_packetdb.hpp:1690` | ☐ |
| `0x09C3` | 8 | CZ_REQ_CASH_BARGAIN_SALE_ITEM_INFO | `clif_parse_sale_refresh` :21598 | `clif_packetdb.hpp:1691` | ☐ |
| `0x09D4` | 2 | — | `clif_parse_NPCShopClosed` :2319 | `clif_packetdb.hpp:1676` | ☐ |
| `0x09D6` | -1 | CZ_NPC_MARKET_PURCHASE | `clif_parse_NPCMarketPurchase` :2428 | `clif_packetdb.hpp:1678` | ☐ |
| `0x09D8` | 2 | — | `clif_parse_NPCMarketClosed` :2376 | `clif_packetdb.hpp:1680` | ☐ |
| `0x0A19` | 2 | CZ_REQ_OPEN_ROULETTE | `clif_parse_roulette_open` :20878 | `clif_packetdb.hpp:1714` | ☐ |
| `0x0A1B` | 2 | CZ_REQ_ROULETTE_INFO | `clif_parse_roulette_info` :20919 | `clif_packetdb.hpp:1716` | ☐ |
| `0x0A1D` | 2 | CZ_REQ_CLOSE_ROULETTE | `clif_parse_roulette_close` :20932 | `clif_packetdb.hpp:1718` | ☐ |
| `0x0A1F` | 2 | CZ_REQ_GENERATE_ROULETTE | `clif_parse_roulette_generate` :21035 | `clif_packetdb.hpp:1720` | ☐ |
| `0x0A21` | 3 | CZ_RECV_ROULETTE_ITEM | `clif_parse_roulette_item` :21099 | `clif_packetdb.hpp:1722` | ☐ |
| `0x0A3D` | 20 | CZ_REQ_APPLY_BARGAIN_SALE_ITEM2 | `clif_parse_sale_add` :21759 | `clif_packetdb.hpp:1783` | ☐ |
| `0x0A48` | 2 | CZ_REQ_STYLE_CLOSE | `clif_parse_stylist_close` :23011 | `clif_packetdb.hpp:1795` | ☐ |
| `0x0A52` | 20 | CZ_REQ_UPLOAD_MACRO_DETECTOR | `clif_parse_captcha_register` :25126 | `clif_packetdb.hpp:1804` | ☐ |
| `0x0A54` | -1 | CZ_UPLOAD_MACRO_DETECTOR_CAPTCHA | `clif_parse_captcha_upload` :25157 | `clif_packetdb.hpp:1805` | ☐ |
| `0x0A56` | 6 | CZ_REQ_APPLY_MACRO_DETECTOR | `clif_parse_macro_reporter_ack` :25350 | `clif_packetdb.hpp:1808` | ☐ |
| `0x0A5A` | 2 | CZ_COMPLETE_APPLY_MACRO_DETECTOR_CAPTCHA | `clif_parse_macro_detector_download_ack` :25285 | `clif_packetdb.hpp:1806` | ☐ |
| `0x0A5C` | 18 | CZ_ACK_ANSWER_MACRO_DETECTOR | `clif_parse_macro_detector_answer` :25297 | `clif_packetdb.hpp:1807` | ☐ |
| `0x0A69` | 6 | CZ_REQ_PREVIEW_MACRO_DETECTOR | `clif_parse_captcha_preview_request` :25189 | `clif_packetdb.hpp:1811` | ☐ |
| `0x0A6C` | 7 | CZ_REQ_PLAYER_AID_IN_RANGE | `clif_parse_macro_reporter_select` :25318 | `clif_packetdb.hpp:1814` | ☐ |
| `0x0AFC` | 16 | CZ_REQ_STYLE_CHANGE2 | `clif_parse_stylist_buy` :22957 | `clif_packetdb.hpp:1924` | ☐ |
| `0x0B0F` | -1 | CZ_NPC_BARTER_MARKET_PURCHASE | `clif_parse_barter_buy` :23267 | `clif_packetdb.hpp:1939` | ☐ |
| `0x0B12` | 2 | CZ_NPC_BARTER_MARKET_CLOSE | `clif_parse_barter_close` :23258 | `clif_packetdb.hpp:1940` | ☐ |
| `0x0B57` | -1 | CZ_NPC_EXPANDED_BARTER_MARKET_PURCHASE | `clif_parse_barter_extended_buy` :23437 | `clif_packetdb.hpp:1970` | ☐ |
| `0x0B58` | 2 | CZ_NPC_EXPANDED_BARTER_MARKET_CLOSE | `clif_parse_barter_extended_close` :23428 | `clif_packetdb.hpp:1971` | ☐ |
| `0x0B6D` | 6 | CZ_SE_CASHSHOP_OPEN2 | `clif_parse_cashshop_open_request` :17266 | `clif_packetdb.hpp:1975` | ☐ |

## Grupo/Guilda/Social/Troca

| Opcode | Tam | Nome | Handler (clif.cpp:linha) | Definido em | Status Unity |
|---|---|---|---|---|---|
| `0x00E4` | 6 | — | `clif_parse_TradeRequest` :12492 | `clif_packetdb.hpp:87` | ☐ |
| `0x00E6` | 3 | — | `clif_parse_TradeAck` :12530 | `clif_packetdb.hpp:89` | ☐ |
| `0x00E8` | 8 | CZ_ADD_EXCHANGE_ITEM | `clif_parse_TradeAddItem` :12538 | `clif_packetdb.hpp:90` | ☐ |
| `0x00EB` | 2 | — | `clif_parse_TradeOk` :12556 | `clif_packetdb.hpp:92` | ☐ |
| `0x00ED` | 2 | — | `clif_parse_TradeCancel` :12564 | `clif_packetdb.hpp:93` | ☐ |
| `0x00EF` | 2 | — | `clif_parse_TradeCommit` :12572 | `clif_packetdb.hpp:94` | ☐ |
| `0x00F9` | 26 | CZ_MAKE_GROUP | `clif_parse_CreateParty` :13798 | `clif_packetdb.hpp:98` | ☐ |
| `0x00FC` | 6 | CZ_REQ_JOIN_GROUP | `clif_parse_PartyInvite` :13846 | `clif_packetdb.hpp:100` | ☐ |
| `0x00FF` | 10 | CZ_JOIN_GROUP | `clif_parse_ReplyPartyInvite` :13880 | `clif_packetdb.hpp:102` | ☐ |
| `0x0100` | 2 | CZ_REQ_LEAVE_GROUP | `clif_parse_LeaveParty` :13910 | `clif_packetdb.hpp:103` | ☐ |
| `0x0103` | 30 | CZ_REQ_EXPEL_GROUP_MEMBER | `clif_parse_RemovePartyMember` :13923 | `clif_packetdb.hpp:106` | ☐ |
| `0x0108` | -1 | — | `clif_parse_PartyMessage` :13969 | `clif_packetdb.hpp:108` | ☐ |
| `0x014D` | 2 | CZ_REQ_GUILD_MENUINTERFACE | `clif_parse_GuildCheckMaster` :14279 | `clif_packetdb.hpp:140` | ☐ |
| `0x014F` | 6 | — | `clif_parse_GuildRequestInfo` :14297 | `clif_packetdb.hpp:1601` | ☐ |
| `0x0151` | 6 | — | `clif_parse_GuildRequestEmblem` :14387 | `clif_packetdb.hpp:143` | ☐ |
| `0x0153` | -1 | — | `clif_parse_GuildChangeEmblem` :14435 | `clif_packetdb.hpp:145` | ☐ |
| `0x0155` | -1 | CZ_REQ_CHANGE_MEMBERPOS | `clif_parse_GuildChangeMemberPosition` :14351 | `clif_packetdb.hpp:147` | ☐ |
| `0x0159` | 54 | CZ_REQ_LEAVE_GUILD | `clif_parse_GuildLeave` :14559 | `clif_packetdb.hpp:150` | ☐ |
| `0x015B` | 54 | CZ_REQ_BAN_GUILD | `clif_parse_GuildExpulsion` :14572 | `clif_packetdb.hpp:151` | ☐ |
| `0x015D` | 42 | CZ_REQ_DISORGANIZE_GUILD | `clif_parse_GuildBreak` :14691 | `clif_packetdb.hpp:152` | ☐ |
| `0x0161` | -1 | — | `clif_parse_GuildChangePositionInfo` :14333 | `clif_packetdb.hpp:154` | ☐ |
| `0x0165` | 30 | — | `clif_parse_CreateGuild` :14258 | `clif_packetdb.hpp:156` | ☐ |
| `0x0168` | 14 | CZ_REQ_JOIN_GUILD | `clif_parse_GuildInvite` :14514 | `clif_packetdb.hpp:158` | ☐ |
| `0x016B` | 10 | CZ_JOIN_GUILD | `clif_parse_GuildReplyInvite` :14547 | `clif_packetdb.hpp:159` | ☐ |
| `0x016E` | 186 | — | `clif_parse_GuildChangeNotice` :14495 | `clif_packetdb.hpp:161` | ☐ |
| `0x0170` | 14 | — | `clif_parse_GuildRequestAlliance` :14601 | `clif_packetdb.hpp:162` | ☐ |
| `0x0172` | 10 | — | `clif_parse_GuildReplyAlliance` :14632 | `clif_packetdb.hpp:163` | ☐ |
| `0x017E` | -1 | — | `clif_parse_GuildMessage` :14585 | `clif_packetdb.hpp:171` | ☐ |
| `0x0180` | 6 | — | `clif_parse_GuildOpposition` :14662 | `clif_packetdb.hpp:172` | ☐ |
| `0x0183` | 10 | — | `clif_parse_GuildDelAlliance` :14645 | `clif_packetdb.hpp:174` | ☐ |
| `0x01E8` | 28 | CZ_MAKE_GROUP2 | `clif_parse_CreateParty2` :13821 | `clif_packetdb.hpp:243` | ☐ |
| `0x01F7` | 14 | CZ_JOIN_BABY | `clif_parse_Adopt_reply` :17616 | `clif_packetdb.hpp:250` | ☐ |
| `0x01F9` | 6 | — | `clif_parse_Adopt_request` :17598 | `clif_packetdb.hpp:252` | ☐ |
| `0x0202` | 26 | — | `clif_parse_FriendsListAdd` :15433 | `clif_shuffle.hpp:4724` | ☐ |
| `0x0203` | 10 | — | `clif_parse_FriendsListRemove` :15555 | `clif_packetdb.hpp:260` | ☐ |
| `0x0208` | 14 | — | `clif_parse_FriendsListReply` :15486 | `clif_packetdb.hpp:277` | ☐ |
| `0x02C4` | 26 | CZ_PARTY_JOIN_REQ | `clif_parse_PartyInvite2` :13858 | `clif_shuffle.hpp:4728` | ☐ |
| `0x02C7` | 7 | CZ_PARTY_JOIN_REQ_ACK | `clif_parse_ReplyPartyInvite2` :13895 | `clif_packetdb.hpp:909` | ☐ |
| `0x02C8` | 3 | CZ_PARTY_CONFIG | `clif_parse_PartyTick` :17771 | `clif_packetdb.hpp:910` | ☐ |
| `0x02DB` | -1 | CZ_BATTLEFIELD_CHAT | `clif_parse_BattleChat` :18512 | `clif_packetdb.hpp:921` | ☐ |
| `0x07D7` | 8 | CZ_GROUPINFO_CHANGE_V2 | `clif_parse_PartyChangeOption` :13937 | `clif_packetdb.hpp:1249` | ☐ |
| `0x07DA` | 6 | — | `clif_parse_PartyChangeLeader` :13982 | `clif_packetdb.hpp:1252` | ☐ |
| `0x0802` | 18 | — | `clif_parse_PartyBookingRegisterReq` :13992 | `clif_shuffle.hpp:4753` | ☐ |
| `0x0819` | -1 | CZ_REQ_TRADE_BUYING_STORE | `clif_parse_ReqTradeBuyingStore` :19341 | `clif_shuffle.hpp:4757` | ☐ |
| `0x08D7` | 28 | — | `clif_parse_bg_queue_apply_request` :18584 | `clif_packetdb.hpp:1525` | ☐ |
| `0x08DA` | 26 | — | `clif_parse_bg_queue_cancel_request` :18669 | `clif_packetdb.hpp:1528` | ☐ |
| `0x08E0` | 51 | — | `clif_parse_bg_queue_lobby_reply` :18715 | `clif_packetdb.hpp:1534` | ☐ |
| `0x08E7` | 10 | — | `clif_parse_PartyBookingSearchReq` :14027 | `clif_packetdb.hpp:1503` | ☐ |
| `0x08E9` | 2 | — | `clif_parse_PartyBookingDeleteReq` :14070 | `clif_packetdb.hpp:1505` | ☐ |
| `0x08EB` | 39 | — | `clif_parse_PartyBookingUpdateReq` :14097 | `clif_packetdb.hpp:1507` | ☐ |
| `0x090A` | 26 | — | `clif_parse_bg_queue_request_queue_number` :18749 | `clif_packetdb.hpp:1536` | ☐ |
| `0x0916` | 26 | CZ_REQ_JOIN_GUILD2 | `clif_parse_GuildInvite2` :14526 | `clif_packetdb.hpp:1538` | ☐ |
| `0x097C` | 4 | CZ_REQ_RANKING | `clif_parse_ranklist` :20270 | `clif_packetdb.hpp:434` | ☐ |
| `0x098D` | -1 | — | `clif_parse_clan_chat` :20646 | `clif_packetdb.hpp:1682` | ☐ |
| `0x0AE6` | 10 | CZ_PARTY_REQ_MASTER_TO_JOIN | `clif_parse_partybooking_join` :25417 | `clif_packetdb.hpp:1980` | ☐ |
| `0x0AF8` | 11 | CZ_PARTY_REQ_ACK_MASTER_TO_JOIN | `clif_parse_partybooking_reply` :25487 | `clif_packetdb.hpp:1981` | ☐ |
| `0x0B28` | 3 | CZ_REQ_MOVE_GUILD_AGIT | `clif_parse_guild_castle_teleport_request` :3456 | `clif_packetdb.hpp:1948` | ☐ |
| `0x0B2C` | 3 | CZ_REQ_AGIT_INVESTMENT | `clif_parse_guild_castle_info_request` :3429 | `clif_packetdb.hpp:1949` | ☐ |
| `0x0B46` | 10 | CZ_REQ_ADD_NEW_EMBLEM | `clif_parse_GuildChangeEmblem2` :14469 | `clif_packetdb.hpp:1953` | ☐ |

## Armazém/Correio/Banco/Leilão

| Opcode | Tam | Nome | Handler (clif.cpp:linha) | Definido em | Status Unity |
|---|---|---|---|---|---|
| `0x0128` | 8 | CZ_MOVE_ITEM_FROM_STORE_TO_CART | `clif_parse_MoveFromKafraToCart` :13699 | `clif_packetdb.hpp:124` | ☐ |
| `0x0129` | 8 | CZ_MOVE_ITEM_FROM_CART_TO_STORE | `clif_parse_MoveToKafraFromCart` :13672 | `clif_packetdb.hpp:125` | ☐ |
| `0x0193` | 2 | — | `clif_parse_CloseKafra` :13726 | `clif_packetdb.hpp:503` | ☐ |
| `0x023B` | 36 | — | `clif_parse_StoragePassword` :13763 | `clif_shuffle.hpp:4726` | ☐ |
| `0x024B` | 4 | — | `clif_parse_Auction_cancelreg` :16978 | `clif_packetdb.hpp:629` | ☐ |
| `0x024C` | 8 | — | `clif_parse_Auction_setitem` :16989 | `clif_packetdb.hpp:630` | ☐ |
| `0x024D` | 12 | CZ_AUCTION_ADD | `clif_parse_Auction_register` :17071 | `clif_packetdb.hpp:666` | ☐ |
| `0x024E` | 6 | — | `clif_parse_Auction_cancel` :17160 | `clif_packetdb.hpp:720` | ☐ |
| `0x024F` | 10 | CZ_AUCTION_BUY | `clif_parse_Auction_bid` :17176 | `clif_packetdb.hpp:633` | ☐ |
| `0x0251` | 34 | CZ_AUCTION_ITEM_SEARCH | `clif_parse_Auction_search` :17210 | `clif_packetdb.hpp:721` | ☐ |
| `0x025C` | 4 | — | `clif_parse_Auction_buysell` :17233 | `clif_packetdb.hpp:702` | ☐ |
| `0x025D` | 6 | — | `clif_parse_Auction_close` :17168 | `clif_packetdb.hpp:708` | ☐ |
| `0x0364` | 8 | CZ_MOVE_ITEM_FROM_BODY_TO_STORE2 | `clif_parse_MoveToKafra` :13620 | `clif_shuffle.hpp:4734` | ☐ |
| `0x0365` | 8 | CZ_MOVE_ITEM_FROM_STORE_TO_BODY2 | `clif_parse_MoveFromKafra` :13652 | `clif_shuffle.hpp:4735` | ☐ |
| `0x09A7` | 10 | CZ_REQ_BANKING_DEPOSIT | `clif_parse_BankDeposit` :7514 | `clif_packetdb.hpp:1649` | ☐ |
| `0x09A9` | 10 | CZ_REQ_BANKING_WITHDRAW | `clif_parse_BankWithdraw` :7557 | `clif_packetdb.hpp:1650` | ☐ |
| `0x09AB` | 6 | CZ_REQ_BANKING_CHECK | `clif_parse_BankCheck` :7471 | `clif_packetdb.hpp:1651` | ☐ |
| `0x09B6` | 6 | CZ_REQ_OPEN_BANKING | `clif_parse_BankOpen` :7392 | `clif_packetdb.hpp:1652` | ☐ |
| `0x09B8` | 6 | CZ_REQ_CLOSE_BANKING | `clif_parse_BankClose` :7435 | `clif_packetdb.hpp:1653` | ☐ |
| `0x09EA` | 11 | CZ_REQ_READ_MAIL | `clif_parse_Mail_read` :16446 | `clif_packetdb.hpp:1742` | ☐ |
| `0x09F3` | 11 | CZ_REQ_ITEM_FROM_MAIL | `clif_parse_Mail_getattach` :16544 | `clif_packetdb.hpp:1750` | ☐ |
| `0x09F5` | 11 | CZ_REQ_DELETE_MAIL | `clif_parse_Mail_delete` :16650 | `clif_packetdb.hpp:1752` | ☐ |
| `0x0A03` | 2 | CZ_REQ_CANCEL_WRITE_MAIL | `clif_parse_Mail_cancelwrite` :16497 | `clif_packetdb.hpp:1754` | ☐ |
| `0x0A04` | 6 | CZ_REQ_ADD_ITEM_TO_MAIL | `clif_parse_Mail_setattach` :16726 | `clif_packetdb.hpp:1755` | ☐ |
| `0x0A06` | 6 | CZ_REQ_REMOVE_ITEM_MAIL | `clif_parse_Mail_winopen` :16797 | `clif_packetdb.hpp:1756` | ☐ |
| `0x0A08` | 26 | CZ_REQ_OPEN_WRITE_MAIL | `clif_parse_Mail_beginwrite` :16475 | `clif_packetdb.hpp:1758` | ☐ |
| `0x0A6E` | -1 | CZ_REQ_WRITE_MAIL2 | `clif_parse_Mail_send` :16818 | `clif_packetdb.hpp:1819` | ☐ |
| `0x0AC1` | 26 | CZ_REQ_REFRESH_MAIL_LIST2 | `clif_parse_Mail_refreshinbox` :16264 | `clif_packetdb.hpp:1868` | ☐ |
| `0x0B97` | 27 | CZ_CHECKNAME2 | `clif_parse_Mail_Receiver_Check` :16521 | `clif_packetdb.hpp:2001` | ☐ |
| `0x0B98` | 6 | CZ_RODEX_RETURN | `clif_parse_Mail_return` :16694 | `clif_packetdb.hpp:2002` | ☐ |

## Outros

| Opcode | Tam | Nome | Handler (clif.cpp:linha) | Definido em | Status Unity |
|---|---|---|---|---|---|
| `0x0118` | 2 | — | `clif_parse_StopAttack` :12580 | `clif_packetdb.hpp:115` | ☐ |
| `0x0197` | 4 | CZ_RESET | `clif_parse_ResetChar` :13568 | `clif_packetdb.hpp:183` | ☐ |
| `0x01E7` | 2 | — | `clif_parse_NoviceDoriDori` :15253 | `clif_packetdb.hpp:242` | ☐ |
| `0x020F` | 10 | — | `clif_parse_PVPInfo` :15637 | `clif_packetdb.hpp:342` | ☐ |
| `0x0254` | 3 | — | `clif_parse_FeelSaveOk` :15651 | `clif_packetdb.hpp:673` | ☐ |
| `0x0292` | 2 | — | `clif_parse_AutoRevive` :15785 | `clif_packetdb.hpp:813` | ☐ |
| `0x029F` | 3 | — | `clif_parse_mercenary_action` :18364 | `clif_packetdb.hpp:819` | ☐ |
| `0x02CF` | 6 | CZ_MEMORIALDUNGEON_COMMAND | `clif_parse_MemorialDungeonCommand` :18897 | `clif_packetdb.hpp:916` | ☐ |
| `0x0447` | 2 | — | `clif_parse_blocking_playcancel` :20015 | `clif_packetdb.hpp:1607` | ☐ |
| `0x044A` | 6 | — | `clif_parse_client_version` :20027 | `clif_packetdb.hpp:1608` | ☐ |
| `0x08FB` | 6 | — | `nullptr` | `clif_packetdb.hpp:1523` | ☐ |
| `0x0978` | 6 | — | `clif_parse_reqworldinfo` :19993 | `clif_packetdb.hpp:1640` | ☐ |
| `0x0A2E` | 6 | — | `clif_parse_change_title` :20765 | `clif_packetdb.hpp:1771` | ☐ |
| `0x0A68` | 3 | — | `clif_parse_open_ui` :21995 | `clif_packetdb.hpp:1906` | ☐ |

## Aliases legados (o servidor aceita, mas o cliente 2021 não usa)

São opcodes antigos que ficaram mapeados para algum handler porque o `clif_packetdb.hpp` é cumulativo. **Não implemente** estes no Unity; use o opcode preferido do mesmo handler acima. A classificação é automática (o opcode atribuído por último a um handler é o preferido); se um alias parecer necessário, confira o `#if PACKETVER` na linha indicada em "Definido em".

| Opcode | Tam | Handler | Preferido | Definido em |
|---|---|---|---|---|
| `0x0072` | 22 | `clif_parse_UseSkillToId` | `0x0438` | `clif_packetdb.hpp:1197` |
| `0x007E` | 105 | `clif_parse_UseSkillToPosMoreInfo` | `0x0367` | `clif_packetdb.hpp:1199` |
| `0x0085` | 10 | `clif_parse_ChangeDir` | `0x0361` | `clif_packetdb.hpp:1200` |
| `0x0089` | 11 | `clif_parse_TickSend` | `0x0360` | `clif_packetdb.hpp:1201` |
| `0x008C` | 14 | `clif_parse_GetCharNameRequest` | `0x0368` | `clif_packetdb.hpp:1202` |
| `0x0094` | 19 | `clif_parse_MoveToKafra` | `0x0364` | `clif_packetdb.hpp:1203` |
| `0x009B` | 34 | `clif_parse_WantToConnection` | `0x0436` | `clif_packetdb.hpp:1204` |
| `0x009F` | 20 | `clif_parse_UseItem` | `0x0439` | `clif_packetdb.hpp:1205` |
| `0x00A2` | 14 | `clif_parse_SolveCharName` | `0x0369` | `clif_packetdb.hpp:1206` |
| `0x00A7` | 9 | `clif_parse_WalkToXY` | `0x035F` | `clif_packetdb.hpp:1207` |
| `0x00F5` | 11 | `clif_parse_TakeItem` | `0x0362` | `clif_packetdb.hpp:1208` |
| `0x00F7` | 17 | `clif_parse_MoveFromKafra` | `0x0365` | `clif_packetdb.hpp:1209` |
| `0x0102` | 6 | `clif_parse_PartyChangeOption` | `0x07D7` | `clif_packetdb.hpp:105` |
| `0x0113` | 25 | `clif_parse_UseSkillToPos` | `0x0366` | `clif_packetdb.hpp:1210` |
| `0x0116` | 17 | `clif_parse_DropItem` | `0x0363` | `clif_packetdb.hpp:1211` |
| `0x012A` | 2 | `clif_parse_RemoveOption` | `0x0B35` | `clif_packetdb.hpp:126` |
| `0x012F` | -1 | `clif_parse_OpenVending` | `0x01B2` | `clif_packetdb.hpp:128` |
| `0x013F` | 26 | `clif_parse_GM_Item_Monster` | `0x09CE` | `clif_packetdb.hpp:132` |
| `0x0190` | 23 | `clif_parse_ActionRequest` | `0x0437` | `clif_packetdb.hpp:1212` |
| `0x01BA` | 26 | `clif_parse_GMShift` | `0x01BB` | `clif_packetdb.hpp:208` |
| `0x01BC` | 26 | `clif_parse_GMRecall` | `0x01BD` | `clif_packetdb.hpp:210` |
| `0x01FD` | 25 | `clif_parse_RepairItem` | `0x0B66` | `clif_packetdb.hpp:256` |
| `0x023F` | 2 | `clif_parse_Mail_refreshinbox` | `0x0AC1` | `clif_packetdb.hpp:617` |
| `0x0241` | 6 | `clif_parse_Mail_read` | `0x09EA` | `clif_packetdb.hpp:619` |
| `0x0243` | 6 | `clif_parse_Mail_delete` | `0x09F5` | `clif_packetdb.hpp:621` |
| `0x0244` | 6 | `clif_parse_Mail_getattach` | `0x09F3` | `clif_packetdb.hpp:622` |
| `0x0246` | 4 | `clif_parse_Mail_winopen` | `0x0A06` | `clif_packetdb.hpp:624` |
| `0x0247` | 8 | `clif_parse_Mail_setattach` | `0x0A04` | `clif_packetdb.hpp:625` |
| `0x0248` | -1 | `clif_parse_Mail_send` | `0x0A6E` | `clif_packetdb.hpp:679` |
| `0x0273` | 30 | `clif_parse_Mail_return` | `0x0B98` | `clif_packetdb.hpp:758` |
| `0x0281` | -1 | `clif_parse_ItemListWindowSelected` | `0x07E4` | `clif_packetdb.hpp:1557` |
| `0x02BA` | 11 | `clif_parse_Hotkey` | `0x0B21` | `clif_packetdb.hpp:901` |
| `0x07EC` | 8 | `clif_parse_MoveToKafra` | `0x0364` | `clif_packetdb.hpp:1562` |
| `0x0804` | 14 | `clif_parse_PartyBookingSearchReq` | `0x08E7` | `clif_packetdb.hpp:1314` |
| `0x0806` | 2 | `clif_parse_PartyBookingDeleteReq` | `0x08E9` | `clif_packetdb.hpp:1315` |
| `0x0808` | 14 | `clif_parse_PartyBookingUpdateReq` | `0x08EB` | `clif_packetdb.hpp:1317` |
| `0x0844` | 2 | `clif_parse_cashshop_open_request` | `0x0B6D` | `clif_packetdb.hpp:1609` |
| `0x085A` | 90 | `clif_parse_UseSkillToPosMoreInfo` | `0x0367` | `clif_packetdb.hpp:1613` |
| `0x085D` | 18 | `clif_parse_PartyBookingRegisterReq` | `0x0802` | `clif_packetdb.hpp:1614` |
| `0x0861` | 8 | `clif_parse_MoveFromKafra` | `0x0365` | `clif_packetdb.hpp:1581` |
| `0x0862` | 10 | `clif_parse_UseSkillToId` | `0x0438` | `clif_packetdb.hpp:1582` |
| `0x0863` | 10 | `clif_parse_UseSkillToPos` | `0x0366` | `clif_packetdb.hpp:1583` |
| `0x0865` | 6 | `clif_parse_TakeItem` | `0x0362` | `clif_packetdb.hpp:1441` |
| `0x0868` | -1 | `clif_parse_ItemListWindowSelected` | `0x07E4` | `clif_packetdb.hpp:1615` |
| `0x086A` | 19 | `clif_parse_WantToConnection` | `0x0436` | `clif_packetdb.hpp:1437` |
| `0x086C` | 8 | `clif_parse_MoveToKafra` | `0x0364` | `clif_packetdb.hpp:1496` |
| `0x086D` | 26 | `clif_parse_PartyInvite2` | `0x02C4` | `clif_packetdb.hpp:1616` |
| `0x086F` | 26 | `clif_parse_FriendsListAdd` | `0x0202` | `clif_packetdb.hpp:1617` |
| `0x0870` | -1 | `clif_parse_ItemListWindowSelected` | `0x07E4` | `clif_packetdb.hpp:1455` |
| `0x0871` | 5 | `clif_parse_ChangeDir` | `0x0361` | `clif_packetdb.hpp:1493` |
| `0x0874` | 8 | `clif_parse_MoveFromKafra` | `0x0365` | `clif_packetdb.hpp:1618` |
| `0x0879` | 41 | `clif_parse_PartyBookingRegisterReq` | `0x0802` | `clif_packetdb.hpp:1592` |
| `0x0881` | 5 | `clif_parse_WalkToXY` | `0x035F` | `clif_packetdb.hpp:1619` |
| `0x0884` | 6 | `clif_parse_SolveCharName` | `0x0369` | `clif_packetdb.hpp:1501` |
| `0x0885` | 5 | `clif_parse_HomMenu` | `0x022D` | `clif_packetdb.hpp:1475` |
| `0x0886` | 2 | `clif_parse_ReqCloseBuyingStore` | `0x0815` | `clif_packetdb.hpp:1620` |
| `0x0887` | 6 | `clif_parse_TickSend` | `0x0360` | `clif_packetdb.hpp:1439` |
| `0x0888` | 19 | `clif_parse_WantToConnection` | `0x0436` | `clif_packetdb.hpp:1621` |
| `0x0889` | 90 | `clif_parse_UseSkillToPosMoreInfo` | `0x0367` | `clif_packetdb.hpp:1585` |
| `0x088A` | 6 | `clif_parse_GetCharNameRequest` | `0x0368` | `clif_packetdb.hpp:1408` |
| `0x088B` | 2 | `clif_parse_SearchStoreInfoNextPage` | `0x0838` | `clif_packetdb.hpp:1431` |
| `0x088D` | 26 | `clif_parse_PartyInvite2` | `0x02C4` | `clif_packetdb.hpp:1419` |
| `0x088E` | 7 | `clif_parse_ActionRequest` | `0x0437` | `clif_packetdb.hpp:1622` |
| `0x0890` | 5 | `clif_parse_ChangeDir` | `0x0361` | `clif_packetdb.hpp:1440` |
| `0x0891` | 6 | `clif_parse_DropItem` | `0x0363` | `clif_packetdb.hpp:1495` |
| `0x0893` | 8 | `clif_parse_MoveToKafra` | `0x0364` | `clif_packetdb.hpp:1404` |
| `0x0897` | 5 | `clif_parse_ChangeDir` | `0x0361` | `clif_packetdb.hpp:1623` |
| `0x0898` | 6 | `clif_parse_GetCharNameRequest` | `0x0368` | `clif_packetdb.hpp:1624` |
| `0x089B` | 10 | `clif_parse_UseSkillToId` | `0x0438` | `clif_packetdb.hpp:1625` |
| `0x089C` | 26 | `clif_parse_FriendsListAdd` | `0x0202` | `clif_packetdb.hpp:1474` |
| `0x089E` | 6 | `clif_parse_DropItem` | `0x0363` | `clif_packetdb.hpp:1586` |
| `0x089F` | 6 | `clif_parse_TakeItem` | `0x0362` | `clif_packetdb.hpp:1587` |
| `0x08A0` | 8 | `clif_parse_MoveToKafra` | `0x0364` | `clif_packetdb.hpp:1588` |
| `0x08A1` | 6 | `clif_parse_ReqClickBuyingStore` | `0x0817` | `clif_packetdb.hpp:1428` |
| `0x08A2` | 14 | `clif_parse_SearchStoreInfoListItemClick` | `0x083C` | `clif_packetdb.hpp:1432` |
| `0x08A5` | 18 | `clif_parse_PartyBookingRegisterReq` | `0x0802` | `clif_packetdb.hpp:1425` |
| `0x08A6` | 8 | `clif_parse_MoveFromKafra` | `0x0365` | `clif_packetdb.hpp:1497` |
| `0x08A8` | 36 | `clif_parse_StoragePassword` | `0x023B` | `clif_packetdb.hpp:1554` |
| `0x08AA` | 7 | `clif_parse_ActionRequest` | `0x0437` | `clif_packetdb.hpp:1421` |
| `0x08AB` | -1 | `clif_parse_SearchStoreInfo` | `0x0835` | `clif_packetdb.hpp:1430` |
| `0x08AC` | 8 | `clif_parse_MoveToKafra` | `0x0364` | `clif_packetdb.hpp:1626` |
| `0x08AD` | 90 | `clif_parse_UseSkillToPosMoreInfo` | `0x0367` | `clif_packetdb.hpp:1407` |
| `0x08E5` | 41 | `clif_parse_PartyBookingRegisterReq` | `0x0802` | `clif_packetdb.hpp:1566` |
| `0x08EF` | 6 | `nullptr` | `0x08FB` | `clif_packetdb.hpp:1511` |
| `0x08F1` | 6 | `nullptr` | `0x08FB` | `clif_packetdb.hpp:1513` |
| `0x08F5` | -1 | `nullptr` | `0x08FB` | `clif_packetdb.hpp:1517` |
| `0x091C` | 26 | `clif_parse_PartyInvite2` | `0x02C4` | `clif_packetdb.hpp:1478` |
| `0x091D` | 41 | `clif_parse_PartyBookingRegisterReq` | `0x0802` | `clif_packetdb.hpp:1539` |
| `0x0922` | -1 | `clif_parse_ReqTradeBuyingStore` | `0x0819` | `clif_packetdb.hpp:1629` |
| `0x0929` | 26 | `clif_parse_PartyInvite2` | `0x02C4` | `clif_packetdb.hpp:1452` |
| `0x0933` | 6 | `clif_parse_TakeItem` | `0x0362` | `clif_packetdb.hpp:1631` |
| `0x0938` | -1 | `clif_parse_ReqOpenBuyingStore` | `0x0811` | `clif_packetdb.hpp:1632` |
| `0x093B` | 8 | `clif_parse_MoveToKafra` | `0x0364` | `clif_packetdb.hpp:1443` |
| `0x093F` | 5 | `clif_parse_HomMenu` | `0x022D` | `clif_packetdb.hpp:1633` |
| `0x0945` | -1 | `clif_parse_ItemListWindowSelected` | `0x07E4` | `clif_packetdb.hpp:1483` |
| `0x0947` | 36 | `clif_parse_StoragePassword` | `0x023B` | `clif_packetdb.hpp:1634` |
| `0x094A` | 6 | `clif_parse_GetCharNameRequest` | `0x0368` | `clif_packetdb.hpp:1589` |
| `0x094B` | 19 | `clif_parse_WantToConnection` | `0x0436` | `clif_packetdb.hpp:1479` |
| `0x094C` | 6 | `clif_parse_SolveCharName` | `0x0369` | `clif_packetdb.hpp:1635` |
| `0x094E` | -1 | `clif_parse_SearchStoreInfo` | `0x0835` | `clif_packetdb.hpp:1636` |
| `0x0953` | 5 | `clif_parse_WalkToXY` | `0x035F` | `clif_packetdb.hpp:1590` |
| `0x0959` | 10 | `clif_parse_UseSkillToPos` | `0x0366` | `clif_packetdb.hpp:1637` |
| `0x0960` | 5 | `clif_parse_ChangeDir` | `0x0361` | `clif_packetdb.hpp:1591` |
| `0x0961` | 36 | `clif_parse_StoragePassword` | `0x023B` | `clif_packetdb.hpp:1476` |
| `0x0963` | 8 | `clif_parse_MoveFromKafra` | `0x0365` | `clif_packetdb.hpp:1444` |
| `0x096A` | 6 | `clif_parse_GetCharNameRequest` | `0x0368` | `clif_packetdb.hpp:1564` |
| `0x09AE` | 20 | `clif_parse_sale_add` | `0x0A3D` | `clif_packetdb.hpp:1685` |
| `0x09E8` | 11 | `clif_parse_Mail_refreshinbox` | `0x0AC1` | `clif_packetdb.hpp:1740` |
| `0x09EC` | -1 | `clif_parse_Mail_send` | `0x0A6E` | `clif_packetdb.hpp:1743` |
| `0x09EE` | 11 | `clif_parse_Mail_refreshinbox` | `0x0AC1` | `clif_packetdb.hpp:1745` |
| `0x09EF` | 11 | `clif_parse_Mail_refreshinbox` | `0x0AC1` | `clif_packetdb.hpp:1746` |
| `0x09F1` | 11 | `clif_parse_Mail_getattach` | `0x09F3` | `clif_packetdb.hpp:1748` |
| `0x0A01` | 3 | `clif_parse_HotkeyRowShift` | `0x0B22` | `clif_packetdb.hpp:1709` |
| `0x0A13` | 26 | `clif_parse_Mail_Receiver_Check` | `0x0B97` | `clif_packetdb.hpp:1760` |
| `0x0A46` | 14 | `clif_parse_stylist_buy` | `0x0AFC` | `clif_packetdb.hpp:1794` |
| `0x0AC0` | 26 | `clif_parse_Mail_refreshinbox` | `0x0AC1` | `clif_packetdb.hpp:1867` |
| `0x0AF4` | 11 | `clif_parse_UseSkillToPos` | `0x0366` | `clif_packetdb.hpp:1901` |
