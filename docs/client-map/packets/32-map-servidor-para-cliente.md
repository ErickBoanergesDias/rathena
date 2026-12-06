# Map server: pacotes Servidor → Cliente (ZC)

> Gerado por `docs/client-map/tools/gen_map_catalog.sh` com **PACKETVER=20211103** a partir das structs em `src/map/packets.hpp` e `src/map/packets_struct.hpp` (tamanhos calculados pelo compilador com `sizeof`).
> `Var` = 1 quando o pacote tem `packetLength` (tamanho variável; o valor da coluna Tam é o cabeçalho mínimo).
> `Enviado por` = primeira função em `src/map/clif.cpp` que monta o pacote (linha). Abra essa função para ver o significado de cada campo.

Total de pacotes ZC com struct/enum nesta versão: **372**. Mais **487** opcodes que só têm tamanho na packetdb (ver final): parte é montada à mão com WFIFO* e parte é de versões antigas que o servidor não envia mais a um cliente 2021.

| Categoria | Qtde |
|---|---|
| Conexão/Sessão | 8 |
| GM/Admin | 1 |
| Movimento/Unidades no mapa | 13 |
| Chat/Mensagens | 22 |
| Status/Personagem/Quest/Pet | 39 |
| Itens/Inventário/Equip/Cart | 58 |
| Combate/Skills/Homun/Merc | 32 |
| NPC/Loja/Script | 63 |
| Grupo/Guilda/Social/Troca | 50 |
| Armazém/Correio/Banco/Leilão | 6 |
| Outros | 80 |

## Conexão/Sessão

| Opcode | Nome | Tam | Var | Definição | Enviado por | Status Unity |
|---|---|---|---|---|---|---|
| `0x0074` | ZC_REFUSE_ENTER | 3 | 0 | `src/map/packets.hpp:590` | `clif_authrefuse` :781 | ☐ |
| `0x007F` | ZC_NOTIFY_TIME | 6 | 0 | `src/map/packets.hpp:2011` | `clif_notify_time` :11188 | ☐ |
| `0x0081` | SC_NOTIFY_BAN | 3 | 0 | `src/map/packets.hpp:596` | `clif_authfail_fd` :824 | ☐ |
| `0x00B3` | ZC_RESTART_ACK | 3 | 0 | `src/map/packets.hpp:602` | `clif_charselectok` :845 | ☐ |
| `0x01D6` | ZC_NOTIFY_MAPPROPERTY2 | 4 | 0 | `src/map/packets.hpp:970` | `clif_map_type` :6908 | ☐ |
| `0x02EB` | ZC_ACCEPT_ENTER | 13 | 0 | `src/map/packets.hpp:561` | `clif_authok` :753 | ☐ |
| `0x0AC7` | ZC_NPCACK_SERVERMOVE | 156 | 0 | `src/map/packets.hpp:715` | `clif_changemapserver` :2169 | ☐ |
| `0x0B1D` | ZC_PING_LIVE | 2 | 0 | `src/map/packets_struct.hpp:4005` | `clif_ping` :22477 | ☐ |

## GM/Admin

| Opcode | Nome | Tam | Var | Definição | Enviado por | Status Unity |
|---|---|---|---|---|---|---|
| `0x0C0C` | ZC_GM_CHECKER | 4 | 0 | `src/map/packets.hpp:1953` | `clif_macro_checker` :25609 | ☐ |

## Movimento/Unidades no mapa

| Opcode | Nome | Tam | Var | Definição | Enviado por | Status Unity |
|---|---|---|---|---|---|---|
| `0x0080` | ZC_NOTIFY_VANISH | 7 | 0 | `src/map/packets.hpp:609` | `clif_clearunit_single` :951 | ☐ |
| `0x0087` | ZC_NOTIFY_PLAYERMOVE | 12 | 0 | `src/map/packets.hpp:686` | `clif_walkok` :2052 | ☐ |
| `0x0088` | ZC_STOPMOVE | 10 | 0 | `src/map/packets.hpp:734` | `clif_fixpos` :2204 | ☐ |
| `0x009C` | ZC_CHANGE_DIRECTION | 9 | 0 | `src/map/packets.hpp:694` | `clif_changed_dir` :11580 | ☐ |
| `0x00D7` | ZC_ROOM_NEWENTRY | 17 | 0 | `src/map/packets.hpp:1710` | `clif_dispchat` :4540 | ☐ |
| `0x00DC` | ZC_MEMBER_NEWENTRY | 28 | 0 | `src/map/packets.hpp:1477` | `clif_addchat` :4666 | ☐ |
| `0x0107` | ZC_NOTIFY_POSITION_TO_GROUPM | 10 | 0 | `src/map/packets_struct.hpp:5112` | `clif_party_xy` :8066 | ☐ |
| `0x0132` | ZC_DISAPPEAR_ENTRY | 6 | 0 | `src/map/packets.hpp:2043` | `clif_closevendingboard` :7626 | ☐ |
| `0x0160` | ZC_POSITION_INFO | 4 | 0 | `src/map/packets_struct.hpp:4888` | `clif_guild_positioninfolist` :8938 | ☐ |
| `0x01FF` | ZC_HIGHJUMP | 10 | 0 | `src/map/packets.hpp:1207` | `clif_slide` :10101 | ☐ |
| `0x09FD` | unit_walkingType | -1 | 1 | `src/map/packets_struct.hpp:92` | `clif_set_unit_walking` :1368 | ☐ |
| `0x09FE` | spawn_unitType | -1 | 1 | `src/map/packets_struct.hpp:60` | `clif_spawn_unit` :1212 | ☐ |
| `0x09FF` | idle_unitType | -1 | 1 | `src/map/packets_struct.hpp:21` | `clif_set_unit_idle` :1040 | ☐ |

## Chat/Mensagens

| Opcode | Nome | Tam | Var | Definição | Enviado por | Status Unity |
|---|---|---|---|---|---|---|
| `0x008D` | ZC_NOTIFY_CHAT | 8 | 0 | `src/map/packets.hpp:2217` | `clif_GlobalMessage` :6755 | ☐ |
| `0x009A` | ZC_BROADCAST | 4 | 0 | `src/map/packets.hpp:204` | `clif_broadcast` :6712 | ☐ |
| `0x00C0` | ZC_EMOTION | 7 | 0 | `src/map/packets.hpp:1978` | `clif_emotion` :9411 | ☐ |
| `0x00D1` | ZC_SETTING_WHISPER_PC | 4 | 0 | `src/map/packets.hpp:2018` | `clif_wisexin` :9622 | ☐ |
| `0x00D2` | ZC_SETTING_WHISPER_STATE | 4 | 0 | `src/map/packets.hpp:2025` | `clif_wisall` :9640 | ☐ |
| `0x00D4` | ZC_WHISPER_LIST | 4 | 0 | `src/map/packets.hpp:2085` | `clif_PMIgnoreList` :15221 | ☐ |
| `0x00D6` | ZC_ACK_CREATE_CHATROOM | 3 | 0 | `src/map/packets.hpp:1076` | `clif_createchat` :4505 | ☐ |
| `0x00DF` | ZC_CHANGE_CHATROOM | 17 | 0 | `src/map/packets.hpp:998` | `clif_changechatstatus` :4565 | ☐ |
| `0x0191` | ZC_TALKBOX_CHATCONTENTS | 27 | 0 | `src/map/packets_struct.hpp:4334` | `clif_talkiebox` :9424 | ☐ |
| `0x01C3` | ZC_BROADCAST2 | 16 | 0 | `src/map/packets.hpp:216` | `clif_broadcast2` :6779 | ☐ |
| `0x0215` | ZC_SKILLMSG | 6 | 0 | `src/map/packets.hpp:2031` | `clif_gospel_info` :10183 | ☐ |
| `0x0291` | ZC_MSG | 4 | 0 | `src/map/packets.hpp:1984` | `clif_msg` :10381 | ☐ |
| `0x07E2` | ZC_MSG_VALUE | 8 | 0 | `src/map/packets.hpp:1998` | `clif_msg_value` :10395 | ☐ |
| `0x07E6` | ZC_MSG_SKILL | 8 | 0 | `src/map/packets.hpp:1991` | `clif_msg_skill` :10411 | ☐ |
| `0x07FD` | ZC_BROADCASTING_SPECIAL_ITEM_OBTAIN_item | 39 | 0 | `src/map/packets_struct.hpp:1040` | — | ☐ |
| `0x09CD` | ZC_MSG_COLOR | 8 | 0 | `src/map/packets.hpp:2262` | `clif_msg_color` :10425 | ☐ |
| `0x09DE` | ZC_WHISPER | 33 | 0 | `src/map/packets_struct.hpp:5350` | `clif_wis_message` :7001 | ☐ |
| `0x09DF` | ZC_ACK_WHISPER | 7 | 0 | `src/map/packets.hpp:1231` | `clif_wis_end` :7041 | ☐ |
| `0x0ADA` | ZC_BROADCAST_ITEMREFINING_RESULT | 32 | 0 | `src/map/packets_struct.hpp:4210` | `clif_broadcast_refine_result` :25105 | ☐ |
| `0x0ADB` | ZC_DEBUGMSG | 8 | 1 | `src/map/packets_struct.hpp:3790` | — | ☐ |
| `0x0B15` | ZC_ACK_OPEN_MSGBOX_EXTEND_BODYITEM_SIZE | 7 | 0 | `src/map/packets_struct.hpp:3823` | `clif_inventory_expansion_response` :23038 | ☐ |
| `0x0B5E` | ZC_GRADE_ENCHANT_BROADCAST_RESULT | 33 | 0 | `src/map/packets_struct.hpp:5331` | `clif_enchantgrade_announce` :24043 | ☐ |

## Status/Personagem/Quest/Pet

| Opcode | Nome | Tam | Var | Definição | Enviado por | Status Unity |
|---|---|---|---|---|---|---|
| `0x00B0` | ZC_PAR_CHANGE | 8 | 0 | `src/map/packets_struct.hpp:359` | `clif_par_change` :3549 | ☐ |
| `0x00B1` | ZC_LONGPAR_CHANGE | 8 | 0 | `?` | `clif_longpar_change` :3561 | ☐ |
| `0x00BC` | ZC_STATUS_CHANGE_ACK | 6 | 0 | `src/map/packets_struct.hpp:4219` | `clif_statusupack` :4290 | ☐ |
| `0x00BD` | ZC_STATUS | 44 | 0 | `src/map/packets.hpp:939` | `clif_initialstatus` :4122 | ☐ |
| `0x00BE` | ZC_STATUS_CHANGE | 5 | 0 | `src/map/packets_struct.hpp:373` | `clif_zc_status_change` :3573 | ☐ |
| `0x010B` | ZC_MVP_GETTING_SPECIAL_EXP | 6 | 0 | `src/map/packets.hpp:1783` | `clif_mvp_exp` :8595 | ☐ |
| `0x0166` | ZC_POSITION_ID_NAME_INFO | 564 | 0 | `src/map/packets_struct.hpp:4874` | — | ☐ |
| `0x019B` | ZC_NOTIFY_EFFECT | 10 | 0 | `src/map/packets.hpp:1125` | `clif_misceffect` :4366 | ☐ |
| `0x01A2` | ZC_PROPERTY_PET | 37 | 0 | `src/map/packets_struct.hpp:5447` | `clif_send_petstatus` :8336 | ☐ |
| `0x01A3` | ZC_FEED_PET | 7 | 0 | `src/map/packets.hpp:2256` | `clif_pet_food` :8374 | ☐ |
| `0x01A4` | ZC_CHANGESTATE_PET | 11 | 0 | `src/map/packets_struct.hpp:5455` | `clif_send_petdata` :8280 | ☐ |
| `0x01AA` | ZC_PET_ACT | 10 | 0 | `src/map/packets.hpp:1756` | `clif_pet_emotion` :8358 | ☐ |
| `0x01AB` | ZC_PAR_CHANGE_USER | 12 | 0 | `src/map/packets.hpp:986` | `clif_changemanner` :3920 | ☐ |
| `0x01F2` | ZC_UPDATE_CHARSTAT | 20 | 0 | `src/map/packets.hpp:885` | `clif_guild_memberlogin_notice` :8683 | ☐ |
| `0x0229` | ZC_STATE_CHANGE | 15 | 0 | `src/map/packets_struct.hpp:4534` | `clif_changeoption_target` :4380 | ☐ |
| `0x0230` | ZC_CHANGESTATE_MER | 12 | 0 | `src/map/packets.hpp:640` | `clif_send_homdata` :1929 | ☐ |
| `0x02DA` | ZC_CONFIG_NOTIFY | 3 | 0 | `src/map/packets.hpp:1959` | `clif_equipcheckbox` :10304 | ☐ |
| `0x043F` | status_change2Type | 25 | 0 | `src/map/packets_struct.hpp:46` | — | ☐ |
| `0x080E` | ZC_NOTIFY_HP_TO_GROUPM | 14 | 0 | `src/map/packets_struct.hpp:5123` | `clif_party_hp` :8094 | ☐ |
| `0x081E` | ZC_EL_PAR_CHANGE | 8 | 0 | `src/map/packets.hpp:1403` | `clif_elemental_updatestatus` :19092 | ☐ |
| `0x0983` | status_changeType | 29 | 0 | `src/map/packets_struct.hpp:40` | — | ☐ |
| `0x0A23` | achievementListType | -1 | 1 | `src/map/packets_struct.hpp:239` | — | ☐ |
| `0x0A24` | achievementUpdateType | 66 | 0 | `src/map/packets_struct.hpp:240` | — | ☐ |
| `0x0A26` | achievementRewardAckType | 7 | 0 | `src/map/packets_struct.hpp:241` | — | ☐ |
| `0x0A30` | ZC_ACK_REQNAMEALL | 106 | 0 | `src/map/packets_struct.hpp:3567` | `clif_name` :9927 | ☐ |
| `0x0A47` | ZC_STYLE_CHANGE_RES | 3 | 0 | `src/map/packets.hpp:2250` | `clif_stylist_response` :22845 | ☐ |
| `0x0A51` | ZC_CHECKNAME | 34 | 0 | `src/map/packets_struct.hpp:1854` | `clif_Mail_Receiver_Ack` :16504 | ☐ |
| `0x0ACB` | ZC_LONGLONGPAR_CHANGE | 12 | 0 | `?` | `clif_longlongpar_change` :3623 | ☐ |
| `0x0AF7` | ZC_ACK_REQNAME_BYGID | 32 | 0 | `src/map/packets.hpp:1741` | `clif_solved_charname` :7057 | ☐ |
| `0x0AFE` | questUpdateType | ? | 0 | `src/map/packets_struct.hpp:297` | — | ☐ |
| `0x0AFF` | questListType | ? | 0 | `src/map/packets_struct.hpp:244` | — | ☐ |
| `0x0B0C` | questAddType | ? | 0 | `src/map/packets_struct.hpp:290` | — | ☐ |
| `0x0B0D` | ZC_REMOVE_EFFECT | 10 | 0 | `src/map/packets.hpp:2254` | `clif_specialeffect_remove` :9757 | ☐ |
| `0x0B20` | ZC_SHORTCUT_KEY_LIST | 271 | 0 | `src/map/packets_struct.hpp:1590` | `clif_hotkeys_send` :11216 | ☐ |
| `0x0B25` | ZC_PAR_4JOB_CHANGE | ? | ? | `?` | — | ☐ |
| `0x0B69` | ZC_NOTIFY_EFFECT3 | 18 | 0 | `src/map/packets_struct.hpp:4441` | — | ☐ |
| `0x0B6B` | ZC_SUMMON_HP_INIT | 14 | 0 | `src/map/packets.hpp:240` | `clif_summon_init` :23520 | ☐ |
| `0x0B6C` | ZC_SUMMON_HP_UPDATE | 12 | 0 | `src/map/packets.hpp:248` | `clif_summon_hp_bar` :23539 | ☐ |
| `0x0BA5` | ZC_HO_PAR_CHANGE | 12 | 0 | `src/map/packets.hpp:1388` | `clif_homunculus_updatestatus` :1768 | ☐ |

## Itens/Inventário/Equip/Cart

| Opcode | Nome | Tam | Var | Definição | Enviado por | Status Unity |
|---|---|---|---|---|---|---|
| `0x009D` | ZC_ITEM_ENTRY | 19 | 0 | `src/map/packets.hpp:2218` | `clif_getareachar_item` :5390 | ☐ |
| `0x00A1` | ZC_ITEM_DISAPPEAR | 6 | 0 | `src/map/packets.hpp:615` | `clif_clearflooritem` :929 | ☐ |
| `0x00AF` | ZC_ITEM_THROW_ACK | 6 | 0 | `src/map/packets.hpp:823` | `clif_dropitem` :2894 | ☐ |
| `0x00FA` | ZC_ACK_MAKE_GROUP | 3 | 0 | `src/map/packets_struct.hpp:5074` | `clif_party_created` :7793 | ☐ |
| `0x010A` | ZC_MVP_GETTING_ITEM | 6 | 0 | `src/map/packets.hpp:2219` | `clif_mvp_item` :8583 | ☐ |
| `0x010D` | ZC_THROW_MVPITEM | 2 | 0 | `src/map/packets.hpp:1788` | `clif_mvp_noitem` :8617 | ☐ |
| `0x0121` | ZC_NOTIFY_CARTITEM_COUNTINFO | 14 | 0 | `src/map/packets_struct.hpp:382` | `clif_cartcount` :3585 | ☐ |
| `0x0125` | ZC_DELETE_ITEM_FROM_CART | 8 | 0 | `src/map/packets.hpp:1161` | `clif_cart_delitem` :7581 | ☐ |
| `0x012B` | ZC_CARTOFF | 2 | 0 | `src/map/packets.hpp:836` | `clif_clearcart` :3304 | ☐ |
| `0x012C` | ZC_ACK_ADDITEM_TO_CART | 3 | 0 | `src/map/packets.hpp:1244` | `clif_cart_additem_ack` :7367 | ☐ |
| `0x013C` | ZC_EQUIP_ARROW | 4 | 0 | `src/map/packets.hpp:1004` | `clif_arrowequip` :4203 | ☐ |
| `0x0179` | ZC_ACK_ITEMIDENTIFY | 5 | 0 | `src/map/packets.hpp:1140` | `clif_item_identified` :7180 | ☐ |
| `0x017D` | ZC_ACK_ITEMCOMPOSITION | 7 | 0 | `src/map/packets.hpp:1133` | `clif_insert_card` :7134 | ☐ |
| `0x0188` | ZC_ACK_ITEMREFINING | 8 | 0 | `src/map/packets.hpp:978` | `clif_refine` :6969 | ☐ |
| `0x018D` | ZC_MAKABLEITEMLIST | 4 | 1 | `src/map/packets.hpp:2220` | `clif_skill_produce_mix_list` :6358 | ☐ |
| `0x018F` | ZC_ACK_REQMAKINGITEM | 8 | 0 | `src/map/packets.hpp:2222` | `clif_produceeffect` :8195 | ☐ |
| `0x01AD` | ZC_MAKINGARROW_LIST | 4 | 1 | `src/map/packets_struct.hpp:3292` | `clif_arrow_create_list` :4240 | ☐ |
| `0x01C8` | useItemAckType | 15 | 0 | `src/map/packets_struct.hpp:312` | `clif_useitemack` :4467 | ☐ |
| `0x01D7` | sendLookType | 11 | 0 | `src/map/packets_struct.hpp:317` | `clif_sprite_change` :3934 | ☐ |
| `0x01FE` | ZC_ACK_ITEMREPAIR | 5 | 0 | `src/map/packets.hpp:1147` | `clif_item_repaireffect` :7232 | ☐ |
| `0x0221` | ZC_NOTIFY_WEAPONITEMLIST | 4 | 1 | `src/map/packets.hpp:2228` | `clif_item_refine_list` :7259 | ☐ |
| `0x0223` | ZC_ACK_WEAPONREFINE | 10 | 0 | `src/map/packets.hpp:2229` | `clif_upgrademessage` :6987 | ☐ |
| `0x025A` | ZC_MAKINGITEM_LIST | 6 | 1 | `src/map/packets_struct.hpp:3357` | `clif_cooking_list` :6413 | ☐ |
| `0x02D3` | ZC_NOTIFY_BIND_ON_EQUIP | 4 | 0 | `src/map/packets.hpp:336` | `clif_notify_bindOnEquip` :20554 | ☐ |
| `0x07FA` | ZC_DELETE_ITEM_FROM_BODY | 8 | 0 | `src/map/packets.hpp:831` | `clif_delitem` :2916 | ☐ |
| `0x0908` | ZC_INVENTORY_TAB | 5 | 0 | `src/map/packets.hpp:524` | `clif_favorite_item` :19924 | ☐ |
| `0x096D` | ZC_MERGE_ITEM_OPEN | 4 | 0 | `src/map/packets_struct.hpp:4129` | `clif_merge_item_open` :21205 | ☐ |
| `0x096F` | ZC_ACK_MERGE_ITEM | 7 | 0 | `src/map/packets_struct.hpp:4116` | `clif_merge_item_ack` :21143 | ☐ |
| `0x0998` | equipitemType | 8 | 0 | `src/map/packets_struct.hpp:217` | — | ☐ |
| `0x0999` | ZC_REQ_WEAR_EQUIP_ACK | 11 | 0 | `src/map/packets_struct.hpp:1276` | `clif_equipitemack` :4311 | ☐ |
| `0x099A` | ZC_REQ_TAKEOFF_EQUIP_ACK | 9 | 0 | `src/map/packets.hpp:1013` | `clif_unequipitemack` :4337 | ☐ |
| `0x09C4` | ZC_ACK_COUNT_BARGAIN_SALE_ITEM | 10 | 0 | `src/map/packets.hpp:155` | `clif_sale_amount` :21584 | ☐ |
| `0x0A3B` | ZC_EQUIPMENT_EFFECT | 9 | 1 | `src/map/packets_struct.hpp:4229` | `clif_hat_effects` :21500 | ☐ |
| `0x0A3F` | ZC_UPDATE_CARDSLOT | 11 | 0 | `src/map/packets_struct.hpp:3780` | — | ☐ |
| `0x0A4E` | ZC_RANDOM_COMBINE_ITEM_UI_OPEN | 6 | 0 | `src/map/packets_struct.hpp:4388` | `clif_laphine_synthesis_open` :23558 | ☐ |
| `0x0A50` | ZC_ACK_RANDOM_COMBINE_ITEM | 4 | 0 | `src/map/packets_struct.hpp:4422` | `clif_laphine_synthesis_result` :23585 | ☐ |
| `0x0AA7` | ZC_MOVE_ITEM_FAILED | 6 | 0 | `src/map/packets_struct.hpp:3638` | — | ☐ |
| `0x0AB4` | ZC_RANDOM_UPGRADE_ITEM_UI_OPEN | 6 | 0 | `src/map/packets_struct.hpp:4568` | `clif_laphine_upgrade_open` :23713 | ☐ |
| `0x0AB7` | ZC_ACK_RANDOM_UPGRADE_ITEM | 4 | 0 | `src/map/packets_struct.hpp:4574` | `clif_laphine_upgrade_result` :23734 | ☐ |
| `0x0ADD` | dropflooritemType | 22 | 0 | `src/map/packets_struct.hpp:131` | `clif_dropflooritem` :864 | ☐ |
| `0x0B08` | ZC_INVENTORY_START | 5 | 1 | `src/map/packets_struct.hpp:1232` | `clif_inventoryStart` :3019 | ☐ |
| `0x0B09` | cartlistnormalType | -1 | 1 | `src/map/packets_struct.hpp:190` | `clif_cartlist` :3242 | ☐ |
| `0x0B0B` | ZC_INVENTORY_END | 4 | 0 | `src/map/packets_struct.hpp:1243` | `clif_inventoryEnd` :3046 | ☐ |
| `0x0B17` | ZC_ACK_EXTEND_BODYITEM_SIZE | 3 | 0 | `src/map/packets_struct.hpp:3831` | `clif_inventory_expansion_result` :23121 | ☐ |
| `0x0B18` | ZC_EXTEND_BODYITEM_SIZE | 4 | 0 | `src/map/packets_struct.hpp:3814` | `clif_inventory_expansion_info` :23017 | ☐ |
| `0x0B37` | ZC_EQUIPWIN_MICROSCOPE | 47 | 0 | `src/map/packets_struct.hpp:1324` | `clif_viewequip_ack` :10321 | ☐ |
| `0x0B39` | cartlistequipType | -1 | 1 | `src/map/packets_struct.hpp:201` | `clif_cartlist` :3242 | ☐ |
| `0x0B3F` | ZC_ACK_ADD_ITEM_RODEX | 64 | 0 | `src/map/packets_struct.hpp:1759` | `clif_Mail_setattachment` :15870 | ☐ |
| `0x0B41` | ZC_ITEM_PICKUP_ACK | 70 | 0 | `src/map/packets_struct.hpp:582` | `clif_additem` :2837 | ☐ |
| `0x0B43` | ZC_CHANGE_ITEM_OPTION | 48 | 0 | `src/map/packets_struct.hpp:3746` | `clif_item_preview` :23745 | ☐ |
| `0x0B45` | ZC_ADD_ITEM_TO_CART | 58 | 0 | `src/map/packets_struct.hpp:2475` | `clif_cart_additem` :7326 | ☐ |
| `0x0B5A` | ZC_GRADE_ENCHANT_MATERIAL_LIST | 34 | 0 | `src/map/packets_struct.hpp:5291` | `clif_enchantgrade_add` :23916 | ☐ |
| `0x0B5D` | ZC_GRADE_ENCHANT_ACK | 10 | 0 | `src/map/packets_struct.hpp:5320` | `clif_enchantgrade_result` :24030 | ☐ |
| `0x0B65` | ZC_REPAIRITEMLIST | 4 | 1 | `src/map/packets_struct.hpp:3315` | `clif_item_repair_list` :7193 | ☐ |
| `0x0B8F` | ZC_OPEN_REFORM_UI | 6 | 0 | `src/map/packets_struct.hpp:5638` | `clif_item_reform_open` :24308 | ☐ |
| `0x0B92` | ZC_ITEM_REFORM_ACK | 5 | 0 | `src/map/packets_struct.hpp:5663` | `clif_item_reform_result` :24327 | ☐ |
| `0x0B9F` | ZC_RESPONSE_ENCHANT | 10 | 0 | `src/map/packets_struct.hpp:5721` | `clif_enchantwindow_result` :24520 | ☐ |
| `0x0BAE` | ZC_ACK_TAKEOFF_EQUIP_ALL | 3 | 0 | `src/map/packets_struct.hpp:5178` | `clif_unequipall_reply` :22807 | ☐ |

## Combate/Skills/Homun/Merc

| Opcode | Nome | Tam | Var | Definição | Enviado por | Status Unity |
|---|---|---|---|---|---|---|
| `0x010E` | ZC_SKILLINFO_UPDATE | 11 | 0 | `src/map/packets.hpp:497` | `clif_skillup` :5831 | ☐ |
| `0x0110` | ZC_ACK_TOUSESKILL | 14 | 0 | `src/map/packets_struct.hpp:2455` | `clif_skill_fail` :6007 | ☐ |
| `0x0115` | ZC_NOTIFY_SKILL_POSITION | 35 | 0 | `src/map/packets_struct.hpp:4726` | — | ☐ |
| `0x0117` | ZC_NOTIFY_GROUNDSKILL | 18 | 0 | `src/map/packets_struct.hpp:4699` | `clif_skill_poseffect` :6196 | ☐ |
| `0x011E` | ZC_ACK_REMEMBER_WARPPOINT | 3 | 0 | `src/map/packets.hpp:951` | `clif_skill_memomessage` :6294 | ☐ |
| `0x0120` | ZC_SKILL_DISAPPEAR | 6 | 0 | `src/map/packets.hpp:1187` | `clif_clearchar_skillunit` :5531 | ☐ |
| `0x0139` | ZC_ATTACK_FAILURE_FOR_DISTANCE | 16 | 0 | `src/map/packets_struct.hpp:5422` | `clif_movetoattack` :8173 | ☐ |
| `0x013A` | ZC_ATTACK_RANGE | 4 | 0 | `src/map/packets_struct.hpp:388` | `clif_attackrange` :3599 | ☐ |
| `0x013B` | ZC_ACTION_FAILURE | 4 | 0 | `src/map/packets.hpp:1118` | `clif_arrow_fail` :4228 | ☐ |
| `0x0147` | ZC_AUTORUN_SKILL | 39 | 0 | `src/map/packets_struct.hpp:4557` | `clif_item_skill` :7304 | ☐ |
| `0x01AC` | ZC_SKILL_UPDATE | 6 | 0 | `src/map/packets.hpp:1199` | `clif_skillunit_update` :5560 | ☐ |
| `0x01D0` | ZC_SPIRITS | 8 | 0 | `src/map/packets_struct.hpp:5462` | `clif_servantball` :1495 | ☐ |
| `0x01D2` | ZC_COMBODELAY | 10 | 0 | `src/map/packets.hpp:1763` | `clif_combo_delay` :8541 | ☐ |
| `0x01DE` | ZC_NOTIFY_SKILL | 33 | 0 | `src/map/packets_struct.hpp:4650` | `clif_skill_damage` :6050 | ☐ |
| `0x01E1` | ZC_SPIRITS2 | 8 | 0 | `src/map/packets_struct.hpp:5469` | — | ☐ |
| `0x0235` | ZC_HOSKILLINFO_LIST | 4 | 1 | `src/map/packets.hpp:658` | `clif_homskillinfoblock` :1969 | ☐ |
| `0x0239` | ZC_HOSKILLINFO_UPDATE | 11 | 0 | `src/map/packets.hpp:668` | `clif_homskillup` :2007 | ☐ |
| `0x02BB` | ZC_EQUIPITEM_DAMAGED | 8 | 0 | `src/map/packets.hpp:1154` | `clif_item_damaged` :7245 | ☐ |
| `0x043D` | ZC_SKILL_POSTDELAY | 8 | 0 | `src/map/packets_struct.hpp:4707` | `clif_skill_cooldown` :6035 | ☐ |
| `0x0441` | ZC_SKILLINFO_DELETE | 4 | 0 | `src/map/packets.hpp:1193` | `clif_deleteskill` :5809 | ☐ |
| `0x0442` | ZC_SKILL_SELECT_REQUEST | 8 | 1 | `src/map/packets_struct.hpp:3300` | `clif_autoshadowspell_list` :19783 | ☐ |
| `0x08CF` | ZC_SPIRITS_ATTRIBUTE | 10 | 0 | `src/map/packets.hpp:631` | `clif_spiritcharm_single` :1546 | ☐ |
| `0x09CB` | ZC_USE_SKILL | 17 | 0 | `src/map/packets_struct.hpp:4677` | `clif_skill_nodamage` :6162 | ☐ |
| `0x0ABE` | ZC_WARPLIST | 6 | 1 | `src/map/packets.hpp:2258` | `clif_skill_warppoint` :6220 | ☐ |
| `0x0AF0` | ZC_UI_ACTION | 10 | 0 | `src/map/packets.hpp:2209` | `clif_attendence_response` :22019 | ☐ |
| `0x0AFB` | ZC_AUTOSPELLLIST | 4 | 1 | `src/map/packets_struct.hpp:3726` | `clif_autospell` :8409 | ☐ |
| `0x0B1A` | ZC_USESKILL_ACK | 29 | 0 | `src/map/packets_struct.hpp:3958` | `clif_skillcasting` :5931 | ☐ |
| `0x0B31` | ZC_ADD_SKILL | 17 | 0 | `src/map/packets_struct.hpp:4260` | `clif_addskill` :5774 | ☐ |
| `0x0B32` | ZC_SKILLINFO_LIST | 4 | 1 | `src/map/packets_struct.hpp:4271` | `clif_skillinfoblock` :5695 | ☐ |
| `0x0B33` | ZC_SKILLINFO_UPDATE2 | 17 | 0 | `src/map/packets_struct.hpp:4287` | `clif_skillinfo` :5854 | ☐ |
| `0x0B68` | ZC_TARGET_SPIRITS | 12 | 0 | `src/map/packets.hpp:284` | `clif_enchantingshadow_spirit` :1570 | ☐ |
| `0x0BA4` | ZC_PROPERTY_HOMUN | 85 | 0 | `src/map/packets_struct.hpp:2759` | `clif_hominfo` :1827 | ☐ |

## NPC/Loja/Script

| Opcode | Nome | Tam | Var | Definição | Enviado por | Status Unity |
|---|---|---|---|---|---|---|
| `0x0091` | ZC_NPCACK_MAPMOVE | 22 | 0 | `src/map/packets.hpp:702` | `clif_changemap` :2154 | ☐ |
| `0x00B4` | ZC_SAY_DIALOG | 8 | 0 | `src/map/packets_struct.hpp:5486` | `clif_scriptmes` :2469 | ☐ |
| `0x00B4` | ZC_SAY_DIALOG2 | 8 | 0 | `src/map/packets_struct.hpp:5496` | — | ☐ |
| `0x00B5` | ZC_WAIT_DIALOG | 6 | 0 | `src/map/packets_struct.hpp:5511` | `clif_scriptnext` :2493 | ☐ |
| `0x00B5` | ZC_WAIT_DIALOG2 | 6 | 0 | `src/map/packets_struct.hpp:5519` | — | ☐ |
| `0x00B6` | ZC_CLOSE_DIALOG | 6 | 0 | `src/map/packets.hpp:759` | `clif_scriptclose` :2518 | ☐ |
| `0x00C4` | ZC_SELECT_DEALTYPE | 6 | 0 | `src/map/packets.hpp:740` | `clif_npcbuysell` :2223 | ☐ |
| `0x00C7` | ZC_PC_SELL_ITEMLIST | 4 | 1 | `src/map/packets.hpp:753` | `clif_selllist` :2265 | ☐ |
| `0x00CA` | ZC_PC_PURCHASE_RESULT | 3 | 0 | `src/map/packets.hpp:45` | `clif_npc_buy_result` :12286 | ☐ |
| `0x00F2` | ZC_NOTIFY_STOREITEM_COUNTINFO | 6 | 0 | `src/map/packets.hpp:1049` | `clif_updatestorageamount` :4885 | ☐ |
| `0x00F6` | ZC_DELETE_ITEM_FROM_STORE | 8 | 0 | `src/map/packets.hpp:1042` | `clif_storageitemremoved` :4936 | ☐ |
| `0x00F8` | ZC_CLOSE_STORE | 2 | 0 | `src/map/packets.hpp:1035` | `clif_storageclose` :4949 | ☐ |
| `0x012D` | ZC_OPENSTORE | 4 | 0 | `src/map/packets.hpp:1167` | `clif_openvendingreq` :7596 | ☐ |
| `0x0131` | ZC_STORE_ENTRY | 86 | 0 | `src/map/packets_struct.hpp:5601` | `clif_showvendingboard` :7608 | ☐ |
| `0x0135` | ZC_PC_PURCHASE_RESULT_FROMMC | 7 | 0 | `src/map/packets.hpp:1175` | `clif_buyvending` :7701 | ☐ |
| `0x0136` | openvendingType | ? | 0 | `src/map/packets_struct.hpp:215` | — | ☐ |
| `0x01B0` | ZC_NPCSPRITE_CHANGE | 11 | 0 | `src/map/packets.hpp:1470` | `clif_class_change` :1470 | ☐ |
| `0x0287` | ZC_PC_CASH_POINT_ITEMLIST | 12 | 1 | `src/map/packets.hpp:2231` | `clif_cashshop_show` :17411 | ☐ |
| `0x028A` | ZC_NPC_SHOWEFST_UPDATE | 18 | 0 | `src/map/packets.hpp:1112` | `clif_changeoption2` :4436 | ☐ |
| `0x0298` | ZC_CASH_TIME_COUNTER | 10 | 0 | `src/map/packets.hpp:2232` | `clif_rental_time` :18376 | ☐ |
| `0x0299` | ZC_CASH_ITEM_DELETE | 8 | 0 | `src/map/packets.hpp:2233` | `clif_rental_expired` :18390 | ☐ |
| `0x07FE` | ZC_PLAY_NPC_BGM | 26 | 0 | `src/map/packets_struct.hpp:5562` | `clif_playBGM` :9652 | ☐ |
| `0x0813` | ZC_MYITEMLIST_BUYING_STORE | 12 | 1 | `src/map/packets.hpp:2235` | `clif_buyingstore_myitemlist` :19220 | ☐ |
| `0x0814` | ZC_BUYING_STORE_ENTRY | 86 | 0 | `src/map/packets_struct.hpp:5593` | `clif_buyingstore_entry` :19247 | ☐ |
| `0x0816` | ZC_DISAPPEAR_BUYING_STORE_ENTRY | 6 | 0 | `src/map/packets_struct.hpp:5630` | `clif_buyingstore_disappear_entry` :19278 | ☐ |
| `0x0818` | ZC_ACK_ITEMLIST_BUYING_STORE | 16 | 1 | `src/map/packets.hpp:2236` | `clif_buyingstore_itemlist` :19313 | ☐ |
| `0x0837` | ZC_SEARCH_STORE_INFO_FAILED | 3 | 0 | `src/map/packets_struct.hpp:3436` | `clif_search_store_info_failed` :19565 | ☐ |
| `0x083A` | ZC_OPEN_SEARCH_STORE_INFO | 5 | 0 | `src/map/packets_struct.hpp:3445` | `clif_open_search_store_info` :19592 | ☐ |
| `0x083D` | ZC_SSILIST_ITEM_CLICK_ACK | 6 | 0 | `src/map/packets_struct.hpp:3452` | `clif_search_store_info_click_ack` :19634 | ☐ |
| `0x0849` | ZC_SE_PC_BUY_CASHITEM_RESULT | 16 | 0 | `src/map/packets_struct.hpp:4140` | `clif_cashshop_result` :17483 | ☐ |
| `0x08C0` | ZC_ACK_SE_CASH_ITEM_LIST2 | 10 | 1 | `src/map/packets.hpp:474` | `clif_parse_CashShopReqTab` :17300 | ☐ |
| `0x08CA` | ZC_ACK_SCHEDULER_CASHITEM | 8 | 1 | `src/map/packets.hpp:2239` | `clif_cashshop_list` :17345 | ☐ |
| `0x08D6` | ZC_CLEAR_DIALOG | 6 | 0 | `src/map/packets.hpp:330` | `clif_scriptclear` :2534 | ☐ |
| `0x09AD` | ZC_ACK_CASH_BARGAIN_SALE_ITEM_INFO | 12 | 0 | `src/map/packets.hpp:94` | `clif_sale_search_reply` :21693 | ☐ |
| `0x09B2` | ZC_NOTIFY_BARGAIN_SALE_SELLING | 10 | 0 | `src/map/packets.hpp:134` | `clif_sale_start` :21557 | ☐ |
| `0x09E5` | ZC_DELETEITEM_FROM_MCSTORE | 18 | 0 | `src/map/packets.hpp:1256` | `clif_vendingreport` :7767 | ☐ |
| `0x09E6` | buyingStoreUpdateItemType | 22 | 0 | `src/map/packets_struct.hpp:322` | `clif_buyingstore_update_item` :19382 | ☐ |
| `0x0A17` | ZC_DYNAMICNPC_CREATE_RESULT | 6 | 0 | `src/map/packets_struct.hpp:5764` | `clif_dynamicnpc_result` :25391 | ☐ |
| `0x0A1C` | rouletteinfoackType | -1 | 1 | `src/map/packets_struct.hpp:235` | `clif_roulette_info` :20892 | ☐ |
| `0x0A1E` | ZC_ACK_CLOSE_ROULETTE | 3 | 0 | `src/map/packets_struct.hpp:4106` | — | ☐ |
| `0x0A22` | roulettercvitemackType | 5 | 0 | `src/map/packets_struct.hpp:237` | `clif_roulette_recvitem_ack` :20945 | ☐ |
| `0x0A28` | ZC_ACK_OPENSTORE2 | 3 | 0 | `src/map/packets.hpp:1181` | `clif_openvending_ack` :7715 | ☐ |
| `0x0A53` | ZC_ACK_UPLOAD_MACRO_DETECTOR | 10 | 0 | `src/map/packets_struct.hpp:4936` | `clif_captcha_upload_request` :25141 | ☐ |
| `0x0A55` | ZC_COMPLETE_UPLOAD_MACRO_DETECTOR_CAPTCHA | 2 | 0 | `src/map/packets_struct.hpp:4953` | `clif_captcha_upload_end` :25179 | ☐ |
| `0x0A57` | ZC_ACK_APPLY_MACRO_DETECTOR | 6 | 0 | `src/map/packets_struct.hpp:4969` | `clif_macro_reporter_status` :25380 | ☐ |
| `0x0A58` | ZC_APPLY_MACRO_DETECTOR | 8 | 0 | `src/map/packets_struct.hpp:4978` | `clif_macro_detector_request` :25239 | ☐ |
| `0x0A59` | ZC_APPLY_MACRO_DETECTOR_CAPTCHA | 8 | 0 | `src/map/packets_struct.hpp:4988` | `clif_macro_detector_request` :25239 | ☐ |
| `0x0A5B` | ZC_REQ_ANSWER_MACRO_DETECTOR | 7 | 0 | `src/map/packets_struct.hpp:5004` | `clif_macro_detector_request_show` :25273 | ☐ |
| `0x0A5D` | ZC_CLOSE_MACRO_DETECTOR | 6 | 0 | `src/map/packets_struct.hpp:5020` | `clif_macro_detector_status` :25307 | ☐ |
| `0x0A6A` | ZC_ACK_PREVIEW_MACRO_DETECTOR | 12 | 0 | `src/map/packets_struct.hpp:5038` | `clif_captcha_preview_response` :25204 | ☐ |
| `0x0A6B` | ZC_PREVIEW_MACRO_DETECTOR_CAPTCHA | 8 | 0 | `src/map/packets_struct.hpp:5048` | `clif_captcha_preview_response` :25204 | ☐ |
| `0x0ADF` | ZC_ACK_REQNAMEALL_NPC | 58 | 0 | `src/map/packets_struct.hpp:3588` | `clif_name` :9927 | ☐ |
| `0x0B3D` | ZC_PC_PURCHASE_ITEMLIST_FROMMC | 12 | 1 | `src/map/packets_struct.hpp:3158` | `clif_vendinglist` :7644 | ☐ |
| `0x0B40` | ZC_PC_PURCHASE_MYITEMLIST | 8 | 1 | `src/map/packets_struct.hpp:3010` | `clif_openvending` :7728 | ☐ |
| `0x0B44` | ZC_ADD_ITEM_TO_STORE | 58 | 0 | `src/map/packets_struct.hpp:2378` | `clif_storageitemadded` :4900 | ☐ |
| `0x0B4E` | ZC_NPC_MARKET_PURCHASE_RESULT | 6 | 0 | `src/map/packets_struct.hpp:4318` | `clif_npc_market_purchase_ack` :2385 | ☐ |
| `0x0B64` | ZC_SEARCH_STORE_INFO_ACK | 7 | 1 | `src/map/packets_struct.hpp:3481` | `clif_search_store_info_ack` :19502 | ☐ |
| `0x0B6E` | ZC_SE_CASHSHOP_OPEN | 14 | 0 | `src/map/packets_struct.hpp:4481` | `clif_cashshop_open` :17249 | ☐ |
| `0x0B77` | ZC_PC_PURCHASE_ITEMLIST | 4 | 1 | `src/map/packets_struct.hpp:3057` | `clif_buylist` :2235 | ☐ |
| `0x0B78` | ZC_NPC_BARTER_MARKET_ITEMINFO | 4 | 1 | `src/map/packets_struct.hpp:3891` | `clif_barter_open` :23196 | ☐ |
| `0x0B79` | ZC_NPC_EXPANDED_BARTER_MARKET_ITEMINFO | 8 | 1 | `src/map/packets.hpp:2143` | `clif_barter_extended_open` :23350 | ☐ |
| `0x0B7A` | ZC_NPC_MARKET_OPEN | 4 | 1 | `src/map/packets_struct.hpp:1538` | `clif_npc_market_open` :2329 | ☐ |
| `0x0BA1` | ZC_DIALOG_TEXT_ALIGN | 3 | 0 | `src/map/packets_struct.hpp:5254` | `clif_set_dialog_align` :25546 | ☐ |

## Grupo/Guilda/Social/Troca

| Opcode | Nome | Tam | Var | Definição | Enviado por | Status Unity |
|---|---|---|---|---|---|---|
| `0x00EA` | ZC_ACK_ADD_EXCHANGE_ITEM | 5 | 0 | `src/map/packets.hpp:410` | `clif_tradeitemok` :4814 | ☐ |
| `0x00EC` | ZC_CONCLUDE_EXCHANGE_ITEM | 3 | 0 | `src/map/packets.hpp:1078` | `clif_tradedeal_lock` :4834 | ☐ |
| `0x00EE` | ZC_CANCEL_EXCHANGE_ITEM | 2 | 0 | `src/map/packets.hpp:1065` | `clif_tradecancelled` :4846 | ☐ |
| `0x00F0` | ZC_EXEC_EXCHANGE_ITEM | 3 | 0 | `src/map/packets.hpp:1060` | `clif_tradecompleted` :4860 | ☐ |
| `0x00F1` | ZC_EXCHANGEITEM_UNDO | 2 | 0 | `src/map/packets.hpp:1054` | `clif_tradeundo` :4874 | ☐ |
| `0x0109` | ZC_NOTIFY_CHAT_PARTY | 8 | 0 | `src/map/packets_struct.hpp:5104` | `clif_party_message` :8040 | ☐ |
| `0x0141` | ZC_COUPLESTATUS | 14 | 0 | `?` | `clif_couplestatus` :3610 | ☐ |
| `0x014C` | ZC_MYGUILD_BASIC_INFO | 4 | 0 | `src/map/packets_struct.hpp:4919` | `clif_guild_allianceinfo` :8820 | ☐ |
| `0x014E` | ZC_ACK_GUILD_MENUINTERFACE | 6 | 0 | `src/map/packets.hpp:842` | `clif_guild_masterormember` :8763 | ☐ |
| `0x015E` | ZC_ACK_DISORGANIZE_GUILD_RESULT | 6 | 0 | `src/map/packets.hpp:1294` | `clif_guild_broken` :9373 | ☐ |
| `0x0162` | ZC_GUILD_SKILLINFO | 6 | 0 | `src/map/packets_struct.hpp:4906` | `clif_guild_skillinfo` :9070 | ☐ |
| `0x0167` | ZC_RESULT_MAKE_GUILD | 3 | 0 | `src/map/packets.hpp:1300` | `clif_guild_created` :8633 | ☐ |
| `0x0169` | ZC_ACK_REQ_JOIN_GUILD | 3 | 0 | `src/map/packets.hpp:1314` | `clif_guild_inviteack` :9159 | ☐ |
| `0x016A` | ZC_REQ_JOIN_GUILD | 30 | 0 | `src/map/packets.hpp:1321` | `clif_guild_invite` :9141 | ☐ |
| `0x016F` | ZC_GUILD_NOTICE | 182 | 0 | `src/map/packets.hpp:1335` | `clif_guild_notice` :9118 | ☐ |
| `0x0171` | ZC_REQ_ALLY_GUILD | 30 | 0 | `src/map/packets.hpp:799` | `clif_guild_reqalliance` :9285 | ☐ |
| `0x0173` | ZC_ACK_REQ_ALLY_GUILD | 3 | 0 | `src/map/packets.hpp:785` | `clif_guild_allianceack` :9306 | ☐ |
| `0x0174` | ZC_ACK_CHANGE_GUILD_POSITIONINFO | 4 | 1 | `src/map/packets.hpp:857` | `clif_guild_positionchanged` :8973 | ☐ |
| `0x017F` | ZC_GUILD_CHAT | 4 | 1 | `src/map/packets.hpp:872` | `clif_guild_message` :9257 | ☐ |
| `0x0181` | ZC_ACK_REQ_HOSTILE_GUILD | 3 | 0 | `src/map/packets.hpp:805` | `clif_guild_oppositionack` :9342 | ☐ |
| `0x0184` | ZC_DELETE_RELATED_GUILD | 10 | 0 | `src/map/packets.hpp:792` | `clif_guild_delalliance` :9322 | ☐ |
| `0x01E6` | ZC_COUPLENAME | 26 | 0 | `src/map/packets.hpp:416` | `clif_callpartner` :9452 | ☐ |
| `0x01EB` | ZC_NOTIFY_POSITION_TO_GUILDM | 10 | 0 | `src/map/packets.hpp:865` | `clif_guild_xy` :3316 | ☐ |
| `0x01F4` | ZC_REQ_EXCHANGE_ITEM | 32 | 0 | `src/map/packets.hpp:380` | `clif_traderequest` :4713 | ☐ |
| `0x01F5` | ZC_ACK_EXCHANGE_ITEM | 9 | 0 | `src/map/packets.hpp:396` | `clif_traderesponse` :4740 | ☐ |
| `0x0201` | ZC_FRIENDS_LIST | 4 | 0 | `src/map/packets.hpp:299` | `clif_friendslist_send` :15356 | ☐ |
| `0x0206` | ZC_FRIENDS_STATE | 35 | 0 | `src/map/packets.hpp:1918` | `clif_friendslist_toggle` :15308 | ☐ |
| `0x02C5` | ZC_PARTY_JOIN_REQ_ACK | 30 | 0 | `src/map/packets_struct.hpp:5093` | `clif_party_invite_reply` :7959 | ☐ |
| `0x02C6` | ZC_PARTY_JOIN_REQ | 30 | 0 | `src/map/packets_struct.hpp:5082` | `clif_party_invite` :7928 | ☐ |
| `0x02C9` | ZC_PARTY_CONFIG | 3 | 0 | `src/map/packets_struct.hpp:4034` | `clif_partyinvitationstate` :7913 | ☐ |
| `0x07FC` | partyleaderchangedType | 10 | 0 | `src/map/packets_struct.hpp:234` | — | ☐ |
| `0x0824` | ZC_FAILED_TRADE_BUYING_STORE_TO_SELLER | 8 | 0 | `src/map/packets.hpp:2237` | `clif_buyingstore_trade_failed_seller` :19425 | ☐ |
| `0x097D` | ZC_ACK_RANKING | 288 | 0 | `src/map/packets.hpp:1630` | `clif_ranklist` :20096 | ☐ |
| `0x097E` | ZC_UPDATE_RANKING_POINT | 12 | 0 | `src/map/packets.hpp:1638` | `clif_update_rankingpoint` :20294 | ☐ |
| `0x0988` | ZC_NOTIFY_CLAN_CONNECTINFO | 6 | 0 | `src/map/packets.hpp:2240` | `clif_clan_onlinecount` :20706 | ☐ |
| `0x0989` | ZC_ACK_CLAN_LEAVE | 2 | 0 | `src/map/packets.hpp:2241` | `clif_clan_leave` :20728 | ☐ |
| `0x098A` | ZC_CLANINFO | 74 | 0 | `src/map/packets_struct.hpp:2104` | `clif_clan_basicinfo` :20667 | ☐ |
| `0x098E` | ZC_NOTIFY_CLAN_CHAT | 28 | 0 | `src/map/packets.hpp:2242` | `clif_clan_message` :20610 | ☐ |
| `0x0A0E` | ZC_BATTLEFIELD_NOTIFY_HP | 14 | 0 | `src/map/packets_struct.hpp:5190` | — | ☐ |
| `0x0AE7` | ZC_PARTY_REQ_MASTER_TO_JOIN | 38 | 0 | `src/map/packets.hpp:433` | `clif_partybooking_ask` :25402 | ☐ |
| `0x0AF6` | ZC_ACK_RANKING2 | 88 | 0 | `src/map/packets.hpp:1647` | `clif_ranklist` :20096 | ☐ |
| `0x0AFA` | ZC_PARTY_JOIN_REQ_ACK_FROM_MASTER | 58 | 0 | `src/map/packets.hpp:450` | `clif_partybooking_reply` :25463 | ☐ |
| `0x0AFD` | ZC_GUILD_POSITION | 8 | 1 | `src/map/packets.hpp:2253` | `clif_guild_position_selected` :9382 | ☐ |
| `0x0B27` | ZC_GUILD_AGIT_INFO | 4 | 1 | `src/map/packets_struct.hpp:4342` | `clif_guild_castle_list` :3360 | ☐ |
| `0x0B2E` | ZC_REQ_ACK_MOVE_GUILD_AGIT | 4 | 0 | `src/map/packets_struct.hpp:4358` | `clif_guild_castle_teleport_res` :3415 | ☐ |
| `0x0B36` | ZC_GUILD_EMBLEM_IMG | 14 | 1 | `src/map/packets_struct.hpp:5842` | — | ☐ |
| `0x0B42` | ZC_ADD_EXCHANGE_ITEM | 62 | 0 | `src/map/packets_struct.hpp:2636` | `clif_tradeadditem` :4760 | ☐ |
| `0x0B47` | ZC_CHANGE_GUILD | 14 | 0 | `src/map/packets_struct.hpp:5806` | `clif_guild_emblem_area` :9053 | ☐ |
| `0x0B67` | ZC_ITEM_PICKUP_PARTY | 33 | 0 | `src/map/packets_struct.hpp:2684` | `clif_party_show_picker` :18935 | ☐ |
| `0x0B7B` | ZC_GUILD_INFO | 118 | 0 | `src/map/packets_struct.hpp:4822` | `clif_guild_basicinfo` :8782 | ☐ |

## Armazém/Correio/Banco/Leilão

| Opcode | Nome | Tam | Var | Definição | Enviado por | Status Unity |
|---|---|---|---|---|---|---|
| `0x09A6` | ZC_BANKING_CHECK | 12 | 0 | `src/map/packets.hpp:343` | `clif_Bank_Check` :7455 | ☐ |
| `0x09A8` | ZC_ACK_BANKING_DEPOSIT | 16 | 0 | `src/map/packets.hpp:359` | `clif_bank_deposit` :7496 | ☐ |
| `0x09AA` | ZC_ACK_BANKING_WITHDRAW | 16 | 0 | `src/map/packets.hpp:351` | `clif_bank_withdraw` :7540 | ☐ |
| `0x09B7` | ZC_ACK_OPEN_BANKING | 4 | 0 | `src/map/packets.hpp:371` | `clif_bank_open` :7377 | ☐ |
| `0x09B9` | ZC_ACK_CLOSE_BANKING | 4 | 0 | `src/map/packets.hpp:365` | `clif_bank_close` :7420 | ☐ |
| `0x09DA` | ZC_ACK_GUILDSTORAGE_LOG | 8 | 0 | `src/map/packets.hpp:183` | `clif_guild_storage_log` :22161 | ☐ |

## Outros

| Opcode | Nome | Tam | Var | Definição | Enviado por | Status Unity |
|---|---|---|---|---|---|---|
| `0x00B7` | ZC_MENU_LIST | 8 | 1 | `src/map/packets.hpp:767` | `clif_scriptmenu` :2629 | ☐ |
| `0x00C2` | ZC_USER_COUNT | 6 | 0 | `src/map/packets.hpp:39` | `clif_user_count` :11674 | ☐ |
| `0x00D8` | ZC_DESTROY_ROOM | 6 | 0 | `src/map/packets.hpp:1090` | `clif_clearchat` :4591 | ☐ |
| `0x00DA` | ZC_REFUSE_ENTER_ROOM | 3 | 0 | `src/map/packets.hpp:1084` | `clif_joinchatfail` :4613 | ☐ |
| `0x00DB` | ZC_ENTER_ROOM | 8 | 0 | `src/map/packets.hpp:1103` | `clif_joinchatok` :4628 | ☐ |
| `0x00DD` | ZC_MEMBER_EXIT | 29 | 0 | `src/map/packets.hpp:1485` | `clif_chat_leave` :4698 | ☐ |
| `0x00E1` | ZC_ROLE_CHANGE | 30 | 0 | `src/map/packets_struct.hpp:4042` | `clif_chat_role` :4682 | ☐ |
| `0x0105` | ZC_DELETE_MEMBER_FROM_GROUP | 31 | 0 | `src/map/packets_struct.hpp:5158` | `clif_party_withdraw` :8026 | ☐ |
| `0x010C` | ZC_MVP | 6 | 0 | `src/map/packets.hpp:1777` | `clif_mvp_effect` :8571 | ☐ |
| `0x0142` | ZC_OPEN_EDITDLG | 6 | 0 | `src/map/packets.hpp:773` | `clif_scriptinput` :2663 | ☐ |
| `0x0144` | ZC_COMPASS | 23 | 0 | `src/map/packets.hpp:816` | `clif_viewpoint` :2718 | ☐ |
| `0x0148` | ZC_RESURRECTION | 8 | 0 | `src/map/packets.hpp:964` | `clif_resurrection` :6854 | ☐ |
| `0x014B` | ZC_NOTIFY_MANNER_POINT_GIVEN | 27 | 0 | `src/map/packets.hpp:2005` | `clif_GM_silence` :9603 | ☐ |
| `0x0156` | ZC_ACK_REQ_CHANGE_MEMBERS | 4 | 1 | `src/map/packets.hpp:907` | `clif_guild_memberpositionchanged` :9004 | ☐ |
| `0x016C` | ZC_UPDATE_GDID | 43 | 0 | `src/map/packets_struct.hpp:5382` | `clif_guild_belonginfo` :8648 | ☐ |
| `0x0189` | ZC_NOTIFY_MAPINFO | 4 | 0 | `src/map/packets.hpp:945` | `clif_skill_teleportmessage` :6314 | ☐ |
| `0x018C` | ZC_MONSTER_INFO | 29 | 0 | `src/map/packets.hpp:1732` | `clif_skill_estimation` :6327 | ☐ |
| `0x0192` | ZC_UPDATE_MAPINFO | 24 | 0 | `src/map/packets.hpp:1797` | `clif_changemapcell` :5364 | ☐ |
| `0x0196` | sc_notickType | 9 | 0 | `src/map/packets_struct.hpp:19` | — | ☐ |
| `0x019E` | ZC_START_CAPTURE | 2 | 0 | `src/map/packets_struct.hpp:5427` | `clif_catch_process` :8214 | ☐ |
| `0x01A0` | ZC_TRYCAPTURE_MONSTER | 3 | 0 | `src/map/packets_struct.hpp:5433` | `clif_pet_roulette` :8227 | ☐ |
| `0x01B3` | ZC_SHOW_IMAGE | 67 | 0 | `src/map/packets_struct.hpp:5339` | `clif_cutin` :2742 | ☐ |
| `0x01B9` | ZC_DISPEL | 6 | 0 | `src/map/packets.hpp:957` | `clif_skillcastcancel` :5974 | ☐ |
| `0x01C9` | graffiti_entryType | ? | 0 | `src/map/packets_struct.hpp:129` | `clif_graffiti` :5408 | ☐ |
| `0x01D1` | ZC_BLADESTOP | 14 | 0 | `src/map/packets.hpp:1771` | `clif_bladestop` :8557 | ☐ |
| `0x01D3` | ZC_SOUND | 35 | 0 | `src/map/packets_struct.hpp:5585` | `clif_soundeffect` :9687 | ☐ |
| `0x01D4` | ZC_OPEN_EDITDLGSTR | 6 | 0 | `src/map/packets.hpp:779` | `clif_scriptinputstr` :2691 | ☐ |
| `0x01EA` | ZC_CONGRATULATION | 6 | 0 | `src/map/packets.hpp:1965` | `clif_wedding_effect` :9440 | ☐ |
| `0x0205` | ZC_DIVORCE | 26 | 0 | `src/map/packets.hpp:1971` | `clif_divorced` :9491 | ☐ |
| `0x0219` | ZC_BLACKSMITH_RANK | 282 | 0 | `src/map/packets.hpp:1555` | `clif_ranklist` :20096 | ☐ |
| `0x021A` | ZC_ALCHEMIST_RANK | 282 | 0 | `src/map/packets.hpp:1561` | `clif_ranklist` :20096 | ☐ |
| `0x021B` | ZC_BLACKSMITH_POINT | 10 | 0 | `src/map/packets.hpp:1568` | `clif_update_rankingpoint` :20294 | ☐ |
| `0x021C` | ZC_ALCHEMIST_POINT | 10 | 0 | `src/map/packets.hpp:1575` | `clif_update_rankingpoint` :20294 | ☐ |
| `0x0224` | ZC_TAEKWON_POINT | 10 | 0 | `src/map/packets.hpp:1582` | `clif_update_rankingpoint` :20294 | ☐ |
| `0x0226` | ZC_TAEKWON_RANK | 282 | 0 | `src/map/packets.hpp:1593` | `clif_ranklist` :20096 | ☐ |
| `0x022F` | ZC_FEED_MER | 7 | 0 | `src/map/packets.hpp:2255` | `clif_hom_food` :2039 | ☐ |
| `0x0236` | ZC_KILLER_POINT | 10 | 0 | `src/map/packets.hpp:1600` | `clif_update_rankingpoint` :20294 | ☐ |
| `0x0238` | ZC_KILLER_RANK | 282 | 0 | `src/map/packets.hpp:1611` | `clif_ranklist` :20096 | ☐ |
| `0x0293` | ZC_BOSS_INFO | 70 | 0 | `src/map/packets.hpp:510` | `clif_bossmapinfo` :17659 | ☐ |
| `0x0440` | ZC_MILLENNIUMSHIELD | 10 | 0 | `src/map/packets.hpp:623` | `clif_millenniumshield_single` :1524 | ☐ |
| `0x08C8` | ZC_NOTIFY_ACT | 34 | 0 | `src/map/packets.hpp:1426` | `clif_damage` :5235 | ☐ |
| `0x08D7` | bgqueue_registerType | 28 | 0 | `src/map/packets_struct.hpp:112` | — | ☐ |
| `0x08D8` | bgqueue_ackType | 27 | 0 | `src/map/packets_struct.hpp:110` | — | ☐ |
| `0x08D9` | bgqueue_notify_entryType | 30 | 0 | `src/map/packets_struct.hpp:117` | — | ☐ |
| `0x08DA` | bgqueue_revokereqType | 26 | 0 | `src/map/packets_struct.hpp:115` | — | ☐ |
| `0x08DB` | bgqueue_notice_deleteType | 27 | 0 | `src/map/packets_struct.hpp:111` | — | ☐ |
| `0x08DF` | bgqueue_battlebeginsType | 50 | 0 | `src/map/packets_struct.hpp:118` | — | ☐ |
| `0x08E0` | bgqueue_battlebeginackType | 51 | 0 | `src/map/packets_struct.hpp:116` | — | ☐ |
| `0x090A` | bgqueue_checkstateType | 26 | 0 | `src/map/packets_struct.hpp:114` | — | ☐ |
| `0x090E` | ZC_ENTRY_QUEUE_INIT | 2 | 0 | `src/map/packets.hpp:221` | `clif_bg_queue_entry_init` :18763 | ☐ |
| `0x0977` | monsterhpType | 14 | 0 | `src/map/packets_struct.hpp:227` | — | ☐ |
| `0x097B` | ZC_PERSONAL_INFOMATION | 16 | 0 | `src/map/packets_struct.hpp:4610` | `clif_display_pinfo` :20370 | ☐ |
| `0x0984` | ZC_EFST_SET_ENTER | 28 | 0 | `src/map/packets.hpp:2056` | `clif_efst_status_change` :6566 | ☐ |
| `0x099B` | maptypeproperty2Type | 8 | 0 | `src/map/packets_struct.hpp:228` | — | ☐ |
| `0x09B3` | ZC_NOTIFY_BARGAIN_SALE_CLOSE | 6 | 0 | `src/map/packets.hpp:144` | `clif_sale_end` :21571 | ☐ |
| `0x09C1` | ZC_C_MARKERINFO | 10 | 0 | `src/map/packets_struct.hpp:4735` | `clif_crimson_marker` :20533 | ☐ |
| `0x09CA` | skill_entryType | 23 | 0 | `src/map/packets_struct.hpp:121` | — | ☐ |
| `0x0A02` | ZC_DRESSROOM_OPEN | 4 | 0 | `src/map/packets.hpp:1698` | `clif_dressing_room` :21423 | ☐ |
| `0x0A15` | ZC_GOLDPCCAFE_POINT | 12 | 0 | `src/map/packets_struct.hpp:5748` | — | ☐ |
| `0x0A20` | roulettgenerateackType | 23 | 0 | `src/map/packets_struct.hpp:236` | `clif_roulette_generate` :21016 | ☐ |
| `0x0A27` | ZC_RECOVERY | 8 | 0 | `src/map/packets.hpp:1215` | `clif_heal` :6839 | ☐ |
| `0x0A6D` | ZC_ACK_PLAYER_AID_IN_RANGE | 4 | 0 | `src/map/packets_struct.hpp:5067` | `clif_macro_reporter_select` :25333 | ☐ |
| `0x0A78` | ZC_VIEW_CAMERAINFO | 15 | 0 | `src/map/packets_struct.hpp:3705` | — | ☐ |
| `0x0AA0` | ZC_OPEN_REFINING_UI | 2 | 0 | `src/map/packets_struct.hpp:4147` | `clif_refineui_open` :22523 | ☐ |
| `0x0AA2` | ZC_REFINING_MATERIAL_LIST | 7 | 1 | `src/map/packets_struct.hpp:4176` | `clif_refineui_info` :22552 | ☐ |
| `0x0AB2` | ZC_GROUP_ISALIVE | 7 | 0 | `src/map/packets.hpp:2251` | `clif_party_dead` :8118 | ☐ |
| `0x0ABD` | ZC_NOTIFY_MEMBERINFO_TO_GROUPM | 10 | 0 | `src/map/packets_struct.hpp:5149` | `clif_party_job_and_level` :8132 | ☐ |
| `0x0AE2` | ZC_UI_OPEN | 7 | 0 | `src/map/packets_struct.hpp:2246` | `clif_ui_open` :21965 | ☐ |
| `0x0AE7` | ZC_ADVENTURER_AGENCY_JOIN_REQ | 38 | 0 | `src/map/packets_struct.hpp:5883` | — | ☐ |
| `0x0AFA` | ZC_ADVENTURER_AGENCY_JOIN_RESULT | 58 | 0 | `src/map/packets_struct.hpp:5871` | — | ☐ |
| `0x0B1B` | ZC_NOTIFY_ACTORINIT | 2 | 0 | `src/map/packets_struct.hpp:4026` | `clif_loadConfirm` :19999 | ☐ |
| `0x0B2D` | ZC_REQ_ACK_AGIT_INVESTMENT | 11 | 0 | `src/map/packets_struct.hpp:4368` | `clif_guild_castleinfo` :3395 | ☐ |
| `0x0B63` | ZC_ACK_READ_RODEX | 24 | 0 | `src/map/packets_struct.hpp:1950` | `clif_Mail_read` :16331 | ☐ |
| `0x0B73` | ZC_SOULENERGY | 8 | 0 | `src/map/packets_struct.hpp:5477` | `clif_soulball` :4962 | ☐ |
| `0x0B7C` | ZC_BAN_LIST | 4 | 0 | `src/map/packets_struct.hpp:4057` | `clif_guild_expulsionlist` :9215 | ☐ |
| `0x0B7D` | ZC_MEMBERMGR_INFO | 4 | 1 | `src/map/packets_struct.hpp:4758` | `clif_guild_memberlist` :8861 | ☐ |
| `0x0B8D` | ZC_REPUTE_INFO | 5 | 1 | `src/map/packets.hpp:261` | `clif_reputation_type` :24251 | ☐ |
| `0x0B8E` | ZC_REPUTE_OPEN | 18 | 0 | `src/map/packets.hpp:269` | `clif_reputation_open` :24295 | ☐ |
| `0x0B9A` | ZC_UI_OPEN2 | 11 | 0 | `src/map/packets_struct.hpp:2261` | — | ☐ |
| `0x0B9A` | ZC_UI_OPEN_V3 | 11 | 0 | `src/map/packets.hpp:276` | `clif_enchantwindow_open` :24498 | ☐ |

## Opcodes só na packetdb (sem struct; montados com WFIFO*/WBUF*)

Procure o opcode em `src/map/clif.cpp` (ex.: `grep -n "0x01d7" src/map/clif.cpp`).

| Opcode | Tam | Nome (comentário em clif.cpp) |
|---|---|---|
| `0x0064` | 55 | — |
| `0x0065` | 17 | — |
| `0x0066` | 3 | — |
| `0x0067` | 37 | — |
| `0x0068` | 46 | — |
| `0x0069` | -1 | — |
| `0x006A` | 23 | — |
| `0x006B` | -1 | — |
| `0x006C` | 3 | — |
| `0x006D` | 149 | — |
| `0x006E` | 3 | — |
| `0x006F` | 2 | — |
| `0x0070` | 3 | — |
| `0x0071` | 28 | — |
| `0x0075` | -1 | — |
| `0x0076` | 9 | — |
| `0x0077` | 5 | — |
| `0x0079` | 53 | — |
| `0x007A` | 58 | — |
| `0x007B` | 60 | — |
| `0x007C` | 44 | — |
| `0x0082` | 2 | — |
| `0x0083` | 2 | — |
| `0x0084` | 2 | — |
| `0x008B` | 2 | — |
| `0x008E` | -1 | — |
| `0x0093` | 2 | — |
| `0x009E` | 17 | ZC_ITEM_FALL_ENTRY (clif.cpp:861) |
| `0x00AE` | -1 | — |
| `0x00BA` | 2 | — |
| `0x00C3` | 8 | ZC_SPRITE_CHANGE (clif.cpp:3932) |
| `0x00C6` | -1 | ZC_PC_PURCHASE_ITEMLIST (clif.cpp:2234) |
| `0x00CB` | 3 | — |
| `0x00CD` | 3 | — |
| `0x00E5` | 26 | ZC_REQ_EXCHANGE_ITEM (clif.cpp:4711) |
| `0x00FB` | -1 | — |
| `0x00FD` | 27 | ZC_ACK_REQ_JOIN_GROUP (clif.cpp:7946) |
| `0x0101` | 6 | ZC_GROUPINFO_CHANGE (clif.cpp:7978) |
| `0x0104` | 79 | ZC_ADD_MEMBER_TO_GROUP (clif.cpp:7804) |
| `0x0114` | 31 | ZC_NOTIFY_SKILL (clif.cpp:6048) |
| `0x0119` | 13 | ZC_STATE_CHANGE (clif.cpp:4378) |
| `0x011F` | 16 | ZC_SKILL_ENTRY (clif.cpp:5425) |
| `0x0138` | 3 | — |
| `0x0145` | 19 | ZC_SHOW_IMAGE (clif.cpp:2733) |
| `0x014A` | 6 | — |
| `0x0150` | 110 | ZC_GUILD_INFO (clif.cpp:8779) |
| `0x0152` | -1 | ZC_GUILD_EMBLEM_IMG (clif.cpp:9032) |
| `0x0154` | -1 | ZC_MEMBERMGR_INFO (clif.cpp:8854) |
| `0x0157` | 6 | — |
| `0x0158` | -1 | — |
| `0x015F` | 42 | — |
| `0x0164` | -1 | — |
| `0x0175` | 6 | — |
| `0x0176` | 106 | — |
| `0x0177` | -1 | — |
| `0x017B` | -1 | — |
| `0x0182` | 106 | — |
| `0x0185` | 34 | — |
| `0x0187` | 6 | — |
| `0x018B` | 4 | — |
| `0x0199` | 4 | ZC_NOTIFY_MAPPROPERTY (clif.cpp:6870) |
| `0x019A` | 14 | — |
| `0x01A6` | -1 | — |
| `0x01A8` | 4 | — |
| `0x01B1` | 7 | — |
| `0x01B5` | 18 | — |
| `0x01B6` | 114 | ZC_GUILD_INFO2 (clif.cpp:8780) |
| `0x01B7` | 6 | — |
| `0x01B8` | 3 | — |
| `0x01BE` | 2 | — |
| `0x01BF` | 3 | — |
| `0x01C0` | 2 | — |
| `0x01C1` | 14 | — |
| `0x01C2` | 10 | — |
| `0x01C6` | 4 | — |
| `0x01C7` | 2 | — |
| `0x01CA` | 3 | — |
| `0x01CB` | 9 | — |
| `0x01CC` | 9 | — |
| `0x01CF` | 28 | — |
| `0x01D8` | 54 | — |
| `0x01D9` | 53 | — |
| `0x01DA` | 60 | — |
| `0x01DB` | 2 | — |
| `0x01DC` | -1 | — |
| `0x01DD` | 47 | — |
| `0x01E0` | 30 | — |
| `0x01E2` | 34 | — |
| `0x01E3` | 14 | — |
| `0x01E4` | 2 | — |
| `0x01E5` | 6 | — |
| `0x01EC` | 26 | — |
| `0x01F0` | -1 | — |
| `0x01F1` | -1 | — |
| `0x01F3` | 10 | — |
| `0x01F6` | 34 | — |
| `0x01F8` | 2 | — |
| `0x01FA` | 48 | — |
| `0x01FB` | 56 | — |
| `0x01FC` | -1 | ZC_REPAIRITEMLIST (clif.cpp:7192) |
| `0x0200` | 26 | — |
| `0x0204` | 18 | — |
| `0x0207` | 34 | — |
| `0x0209` | 36 | — |
| `0x020A` | 10 | — |
| `0x020D` | -1 | — |
| `0x020E` | 32 | — |
| `0x0210` | 22 | — |
| `0x0214` | 42 | — |
| `0x0216` | 6 | — |
| `0x021E` | 6 | — |
| `0x021F` | 66 | — |
| `0x0220` | 10 | — |
| `0x0227` | 18 | — |
| `0x0228` | 18 | — |
| `0x022A` | 58 | — |
| `0x022B` | 57 | — |
| `0x022C` | 65 | — |
| `0x022E` | 71 | ZC_PROPERTY_HOMUN (clif.cpp:1825) |
| `0x023A` | 4 | — |
| `0x023C` | 6 | — |
| `0x023D` | -1 | — |
| `0x023E` | 8 | — |
| `0x0240` | -1 | ZC_MAIL_REQ_GET_LIST (clif.cpp:16061) |
| `0x0242` | -1 | ZC_MAIL_REQ_OPEN (clif.cpp:16325) |
| `0x0245` | 3 | ZC_MAIL_REQ_GET_ITEM (clif.cpp:15921) |
| `0x0249` | 3 | ZC_MAIL_REQ_SEND (clif.cpp:15959) |
| `0x024A` | 70 | ZC_MAIL_RECEIVE (clif.cpp:16026) |
| `0x0250` | 3 | — |
| `0x0252` | -1 | — |
| `0x0253` | 3 | — |
| `0x0255` | 5 | ZC_ACK_MAIL_ADD_ITEM (clif.cpp:15860) |
| `0x0256` | 5 | — |
| `0x0257` | 8 | ZC_ACK_MAIL_DELETE (clif.cpp:15983) |
| `0x0258` | 2 | — |
| `0x0259` | 3 | — |
| `0x025E` | 4 | — |
| `0x025F` | 6 | — |
| `0x0260` | 6 | — |
| `0x0261` | 11 | — |
| `0x0262` | 11 | — |
| `0x0263` | 11 | — |
| `0x0264` | 20 | — |
| `0x0265` | 20 | — |
| `0x0266` | 30 | — |
| `0x0267` | 4 | — |
| `0x0268` | 4 | — |
| `0x0269` | 4 | — |
| `0x026A` | 4 | — |
| `0x026B` | 4 | — |
| `0x026C` | 4 | — |
| `0x026D` | 4 | — |
| `0x026F` | 2 | — |
| `0x0270` | 2 | — |
| `0x0271` | 40 | — |
| `0x0272` | 44 | — |
| `0x0274` | 8 | — |
| `0x0277` | 84 | — |
| `0x0278` | 2 | — |
| `0x0279` | 2 | — |
| `0x027A` | -1 | — |
| `0x027B` | 14 | — |
| `0x027C` | 60 | — |
| `0x027D` | 62 | — |
| `0x027E` | -1 | — |
| `0x027F` | 8 | — |
| `0x0280` | 12 | — |
| `0x0282` | 284 | — |
| `0x0283` | 6 | — |
| `0x0284` | 14 | — |
| `0x0285` | 6 | — |
| `0x0286` | 4 | — |
| `0x0289` | 12 | — |
| `0x028B` | -1 | — |
| `0x028C` | 46 | — |
| `0x028D` | 34 | — |
| `0x028E` | 4 | — |
| `0x028F` | 6 | — |
| `0x0290` | 4 | — |
| `0x0294` | 10 | — |
| `0x029B` | 80 | — |
| `0x029C` | 66 | — |
| `0x029D` | -1 | — |
| `0x029E` | 11 | — |
| `0x02A0` | -1 | — |
| `0x02A1` | -1 | — |
| `0x02A2` | 8 | — |
| `0x02A3` | -1 | — |
| `0x02A4` | -1 | — |
| `0x02A5` | 8 | — |
| `0x02A6` | -1 | — |
| `0x02A7` | -1 | — |
| `0x02A8` | 162 | — |
| `0x02A9` | 58 | — |
| `0x02AA` | 4 | — |
| `0x02AB` | 36 | — |
| `0x02AC` | 6 | — |
| `0x02AD` | 8 | — |
| `0x02B0` | 85 | — |
| `0x02B1` | -1 | ZC_ALL_QUEST_LIST (clif.cpp:17881) |
| `0x02B2` | -1 | — |
| `0x02B3` | 107 | ZC_ADD_QUEST (clif.cpp:18020) |
| `0x02B4` | 6 | — |
| `0x02B5` | -1 | ZC_UPDATE_MISSION_HUNT (clif.cpp:18113) |
| `0x02B7` | 7 | — |
| `0x02B9` | 191 | ZC_SHORTCUT_KEY_LIST (clif.cpp:11212) |
| `0x02BC` | 6 | — |
| `0x02BF` | -1 | — |
| `0x02C0` | -1 | — |
| `0x02C1` | -1 | — |
| `0x02C2` | -1 | — |
| `0x02CA` | 3 | — |
| `0x02CB` | 65 | — |
| `0x02CC` | 4 | — |
| `0x02CD` | 71 | — |
| `0x02CE` | 10 | — |
| `0x02D5` | 2 | — |
| `0x02D9` | 10 | ZC_CONFIG (clif.cpp:10281) |
| `0x02DC` | -1 | ZC_BATTLEFIELD_CHAT (clif.cpp:18487) |
| `0x02DD` | 32 | — |
| `0x02DE` | 6 | — |
| `0x02DF` | 36 | — |
| `0x02E0` | 34 | ZC_BATTLEFIELD_NOTIFY_HP (clif.cpp:18418) |
| `0x02E2` | 20 | — |
| `0x02E3` | 22 | — |
| `0x02E4` | 11 | — |
| `0x02E5` | 9 | — |
| `0x02E6` | 6 | — |
| `0x02E7` | -1 | — |
| `0x02EC` | 67 | — |
| `0x02ED` | 59 | — |
| `0x02EE` | 60 | — |
| `0x02EF` | 8 | — |
| `0x02F0` | 10 | — |
| `0x02F2` | 2 | — |
| `0x02F3` | -1 | — |
| `0x02F4` | -1 | — |
| `0x02F5` | -1 | — |
| `0x02F6` | -1 | — |
| `0x02F7` | -1 | — |
| `0x02F8` | -1 | — |
| `0x02F9` | -1 | — |
| `0x02FA` | -1 | — |
| `0x02FB` | -1 | — |
| `0x02FC` | -1 | — |
| `0x02FD` | -1 | — |
| `0x02FE` | -1 | — |
| `0x02FF` | -1 | — |
| `0x0300` | -1 | — |
| `0x0301` | -1 | — |
| `0x0302` | -1 | — |
| `0x0303` | -1 | — |
| `0x0304` | -1 | — |
| `0x0305` | -1 | — |
| `0x0306` | -1 | — |
| `0x0307` | -1 | — |
| `0x0308` | -1 | — |
| `0x0309` | -1 | — |
| `0x030A` | -1 | — |
| `0x030B` | -1 | — |
| `0x030C` | -1 | — |
| `0x030D` | -1 | — |
| `0x030E` | -1 | — |
| `0x030F` | -1 | — |
| `0x0310` | -1 | — |
| `0x0311` | -1 | — |
| `0x0312` | -1 | — |
| `0x0313` | -1 | — |
| `0x0314` | -1 | — |
| `0x0315` | -1 | — |
| `0x0316` | -1 | — |
| `0x0317` | -1 | — |
| `0x0318` | -1 | — |
| `0x0319` | -1 | — |
| `0x031A` | -1 | — |
| `0x031B` | -1 | — |
| `0x031C` | -1 | — |
| `0x031D` | -1 | — |
| `0x031E` | -1 | — |
| `0x031F` | -1 | — |
| `0x0320` | -1 | — |
| `0x0321` | -1 | — |
| `0x0322` | -1 | — |
| `0x0323` | -1 | — |
| `0x0324` | -1 | — |
| `0x0325` | -1 | — |
| `0x0326` | -1 | — |
| `0x0327` | -1 | — |
| `0x0328` | -1 | — |
| `0x0329` | -1 | — |
| `0x032A` | -1 | — |
| `0x032B` | -1 | — |
| `0x032C` | -1 | — |
| `0x032D` | -1 | — |
| `0x032E` | -1 | — |
| `0x032F` | -1 | — |
| `0x0330` | -1 | — |
| `0x0331` | -1 | — |
| `0x0332` | -1 | — |
| `0x0333` | -1 | — |
| `0x0334` | -1 | — |
| `0x0335` | -1 | — |
| `0x0336` | -1 | — |
| `0x0337` | -1 | — |
| `0x0338` | -1 | — |
| `0x0339` | -1 | — |
| `0x033A` | -1 | — |
| `0x033B` | -1 | — |
| `0x033C` | -1 | — |
| `0x033D` | -1 | — |
| `0x033E` | -1 | — |
| `0x033F` | -1 | — |
| `0x0340` | -1 | — |
| `0x0341` | -1 | — |
| `0x0342` | -1 | — |
| `0x0343` | -1 | — |
| `0x0344` | -1 | — |
| `0x0345` | -1 | — |
| `0x0346` | -1 | — |
| `0x0347` | -1 | — |
| `0x0348` | -1 | — |
| `0x0349` | -1 | — |
| `0x034A` | -1 | — |
| `0x034B` | -1 | — |
| `0x034C` | -1 | — |
| `0x034D` | -1 | — |
| `0x034E` | -1 | — |
| `0x034F` | -1 | — |
| `0x0350` | -1 | — |
| `0x0351` | -1 | — |
| `0x0352` | -1 | — |
| `0x0353` | -1 | — |
| `0x0354` | -1 | — |
| `0x0355` | -1 | — |
| `0x0356` | -1 | — |
| `0x0357` | -1 | — |
| `0x0358` | -1 | — |
| `0x0359` | -1 | — |
| `0x035A` | -1 | — |
| `0x035B` | -1 | — |
| `0x035C` | 2 | — |
| `0x035D` | -1 | — |
| `0x035E` | 2 | — |
| `0x0389` | -1 | — |
| `0x040C` | -1 | — |
| `0x040D` | -1 | — |
| `0x040E` | -1 | — |
| `0x040F` | -1 | — |
| `0x0410` | -1 | — |
| `0x0411` | -1 | — |
| `0x0412` | -1 | — |
| `0x0413` | -1 | — |
| `0x0414` | -1 | — |
| `0x0415` | -1 | — |
| `0x0416` | -1 | — |
| `0x0417` | -1 | — |
| `0x0418` | -1 | — |
| `0x0419` | -1 | — |
| `0x041A` | -1 | — |
| `0x041B` | -1 | — |
| `0x041C` | -1 | — |
| `0x041D` | -1 | — |
| `0x041E` | -1 | — |
| `0x041F` | -1 | — |
| `0x0420` | -1 | — |
| `0x0421` | -1 | — |
| `0x0422` | -1 | — |
| `0x0423` | -1 | — |
| `0x0424` | -1 | — |
| `0x0425` | -1 | — |
| `0x0426` | -1 | — |
| `0x0427` | -1 | — |
| `0x0428` | -1 | — |
| `0x0429` | -1 | — |
| `0x042A` | -1 | — |
| `0x042B` | -1 | — |
| `0x042C` | -1 | — |
| `0x042D` | -1 | — |
| `0x042E` | -1 | — |
| `0x042F` | -1 | — |
| `0x0430` | -1 | — |
| `0x0431` | -1 | — |
| `0x0432` | -1 | — |
| `0x0433` | -1 | — |
| `0x0434` | -1 | — |
| `0x0435` | -1 | — |
| `0x043E` | -1 | — |
| `0x0444` | -1 | — |
| `0x0445` | 10 | — |
| `0x0446` | 14 | — |
| `0x0448` | -1 | — |
| `0x0449` | 4 | — |
| `0x07D8` | 8 | ZC_REQ_GROUPINFO_CHANGE_V2 (clif.cpp:7979) |
| `0x07D9` | 268 | — |
| `0x07E3` | 6 | — |
| `0x07E5` | 8 | — |
| `0x07E7` | 32 | — |
| `0x07E8` | -1 | — |
| `0x07E9` | 5 | — |
| `0x07F6` | 14 | — |
| `0x07F7` | -1 | — |
| `0x07F8` | -1 | — |
| `0x07F9` | -1 | — |
| `0x0803` | 4 | — |
| `0x0805` | -1 | — |
| `0x0807` | 4 | — |
| `0x0809` | 50 | — |
| `0x080A` | 18 | — |
| `0x080B` | 6 | — |
| `0x0810` | 3 | — |
| `0x0812` | 8 | — |
| `0x081A` | 4 | — |
| `0x081B` | 10 | ZC_UPDATE_ITEM_FROM_BUYING_STORE (clif.cpp:19380) |
| `0x081C` | 10 | — |
| `0x081D` | 22 | — |
| `0x0820` | 11 | — |
| `0x084B` | 19 | ZC_ITEM_FALL_ENTRY4 (clif.cpp:862) |
| `0x0856` | -1 | — |
| `0x0857` | -1 | — |
| `0x0858` | -1 | — |
| `0x08B3` | -1 | — |
| `0x08C7` | 20 | ZC_SKILL_ENTRY3 (clif.cpp:5426) |
| `0x08D2` | 10 | ZC_FASTMOVE (clif.cpp:19938) |
| `0x08DC` | 26 | — |
| `0x08DE` | 27 | — |
| `0x08E1` | 51 | — |
| `0x08E3` | 149 | — |
| `0x08E6` | 4 | — |
| `0x08E8` | -1 | — |
| `0x08EA` | 4 | — |
| `0x08EC` | 73 | — |
| `0x08ED` | 43 | — |
| `0x08EE` | 6 | — |
| `0x08F0` | 6 | — |
| `0x08F2` | 36 | — |
| `0x08F3` | -1 | — |
| `0x08F4` | 6 | — |
| `0x08F6` | 22 | — |
| `0x08F7` | 3 | — |
| `0x08F8` | 7 | — |
| `0x08F9` | 6 | — |
| `0x08FA` | 6 | — |
| `0x08FE` | -1 | ZC_HUNTING_QUEST_INFO (clif.cpp:18021) |
| `0x090F` | -1 | — |
| `0x0914` | -1 | — |
| `0x0915` | -1 | — |
| `0x0979` | 50 | — |
| `0x097A` | -1 | ZC_ALL_QUEST_LIST2 (clif.cpp:17882) |
| `0x097F` | -1 | — |
| `0x099F` | 22 | ZC_SKILL_ENTRY4 (clif.cpp:5427) |
| `0x09AF` | 4 | ZC_ACK_APPLY_BARGAIN_SALE_ITEM (clif.cpp:21744) |
| `0x09B1` | 4 | ZC_ACK_REMOVE_BARGAIN_SALE_ITEM (clif.cpp:21780) |
| `0x09D1` | 14 | ZC_PROGRESS_ACTOR (clif.cpp:11354) |
| `0x09D7` | -1 | — |
| `0x09DB` | -1 | — |
| `0x09DC` | -1 | — |
| `0x09DD` | -1 | — |
| `0x09E7` | 3 | ZC_NOTIFY_UNREADMAIL (clif.cpp:16027) |
| `0x09ED` | 3 | ZC_ACK_WRITE_MAIL (clif.cpp:15963) |
| `0x09F0` | -1 | ZC_ACK_MAIL_LIST (clif.cpp:16065) |
| `0x09F2` | 12 | ZC_ACK_ZENY_FROM_MAIL (clif.cpp:15926) |
| `0x09F4` | 12 | ZC_ACK_ITEM_FROM_MAIL (clif.cpp:15927) |
| `0x09F6` | 11 | ZC_ACK_DELETE_MAIL (clif.cpp:15987) |
| `0x09F7` | 75 | ZC_PROPERTY_HOMUN_2 (clif.cpp:1826) |
| `0x09F8` | -1 | ZC_ALL_QUEST_LIST3 (clif.cpp:17883) |
| `0x09F9` | 143 | ZC_ADD_QUEST_EX (clif.cpp:18022) |
| `0x09FA` | -1 | ZC_UPDATE_MISSION_HUNT_EX (clif.cpp:18114) |
| `0x09FC` | 6 | ZC_PET_EVOLUTION_RESULT (clif.cpp:21936) |
| `0x0A00` | 269 | — |
| `0x0A07` | 9 | — |
| `0x0A12` | 27 | ZC_ACK_OPEN_WRITE_MAIL (clif.cpp:16463) |
| `0x0A14` | 10 | ZC_CHECK_RECEIVE_CHARACTER_NAME (clif.cpp:16502) |
| `0x0A1A` | 23 | ZC_ACK_OPEN_ROULETTE (clif.cpp:20853) |
| `0x0A2F` | 7 | — |
| `0x0A32` | 2 | — |
| `0x0A44` | -1 | — |
| `0x0A4A` | 6 | — |
| `0x0A4B` | 22 | — |
| `0x0A4C` | 28 | — |
| `0x0A7D` | -1 | ZC_ACK_MAIL_LIST2 (clif.cpp:16067) |
| `0x0A98` | 10 | — |
| `0x0A9A` | 10 | — |
| `0x0A9B` | -1 | — |
| `0x0A9D` | 4 | — |
| `0x0AA5` | -1 | ZC_MEMBERMGR_INFO2 (clif.cpp:8860) |
| `0x0ACC` | 18 | — |
| `0x0ADE` | 6 | — |
