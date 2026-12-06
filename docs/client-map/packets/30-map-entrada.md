# Map server (porta 5121): entrada no mundo, sessão e desconexão

Este arquivo cobre só o que a Etapa 1 precisa no map-server: conectar, ser aceito ou recusado, carregar o mapa, manter a sessão viva e sair. O catálogo completo do mundo (Etapa 2) está em `31-map-cliente-para-servidor.md` e `32-map-servidor-para-cliente.md`.

Fonte: `src/map/clif.cpp` (despacho `clif_parse` `:25665-25800`), structs em `src/map/packets.hpp`, tamanhos de entrada em `src/map/clif_packetdb.hpp` + `src/map/clif_shuffle.hpp`.

## Pacotes da entrada no mapa

| Dir | Opcode | Nome | Tam | Uso | Definição | Função |
|---|---|---|---|---|---|---|
| C→S | `0x0436` | CZ_ENTER2 | **23** | Pedir entrada com as chaves de sessão | `clif_shuffle.hpp:4744-4745` | `clif_parse_WantToConnection` `clif.cpp:10646` |
| S→C | `0x0283` | ZC_AID | 6 | Confirma o account id (`[2]u32 AID`) logo após o 0x0436 | packetdb `clif_packetdb.hpp` | `clif.cpp:10734-10738` |
| S→C | `0x02EB` | ZC_ACCEPT_ENTER | 13 | Aceito: hora do servidor + posição inicial | `packets.hpp:562-571` | `clif_authok` `clif.cpp:753` |
| S→C | `0x0074` | ZC_REFUSE_ENTER | 3 | Recusado (erro de tipo de cliente/ID) | `packets.hpp:585-590` | `clif_authrefuse` `clif.cpp:781` |
| S→C | `0x006A` | (AC_REFUSE_LOGIN antigo) | 23 | `0x0436` malformado: `[2]u8 err` + 20 bytes | packetdb | `clif.cpp:10670-10688`, `:10703-10710` |
| S→C | `0x0081` | SC_NOTIFY_BAN | 3 | Desconexão com motivo (tabela abaixo) | `packets.hpp:592-596` | `clif_authfail_fd` `clif.cpp:824` |
| C→S | `0x007D` | CZ_NOTIFY_ACTORINIT | 2 | "Terminei de carregar o mapa" | `clif_packetdb.hpp:32` | `clif_parse_LoadEndAck` `clif.cpp:10747` |
| C→S | `0x0360` | CZ_REQUEST_TIME2 | 6 | Sincronizar tempo / keepalive (`[2]u32 client_tick`) | `clif_shuffle.hpp:4730` | `clif_parse_TickSend` `clif.cpp:11202` |
| S→C | `0x007F` | ZC_NOTIFY_TIME | 6 | Resposta com `[2]u32 server_tick` | `packets.hpp:2007-2011` | `clif_notify_time` `clif.cpp:11188` |
| S→C | `0x0B1D` | ZC_PING_LIVE | 2 | Ping do servidor se ficou muito tempo sem enviar nada | `packets_struct.hpp:4002-4005` | `clif_ping` `clif.cpp:22477` |
| C→S | `0x0B1C` | CZ_PING_LIVE | 2 | Resposta ao ping (o servidor ignora o conteúdo) | `clif_packetdb.hpp:1944` | `clif_parse_dull` |
| C→S | `0x00B2` | CZ_RESTART | 3 | `[2]u8 type`: 0 = renascer, 1 = voltar à seleção de personagem | `clif_packetdb.hpp:61` | `clif_parse_Restart` `clif.cpp:11838` |
| S→C | `0x00B3` | ZC_RESTART_ACK | 3 | `[2]u8 type`: 1 = pode desconectar e voltar ao char | `packets.hpp:598-602` | `clif_charselectok` `clif.cpp:845` |
| C→S | `0x018A` | CZ_REQ_DISCONNECT | 4 | Sair do jogo (`[2]u16 type=0`) | `clif_packetdb.hpp:177` | `clif_parse_QuitGame` `clif.cpp:11449` |
| S→C | `0x018B` | ZC_ACK_REQ_DISCONNECT | 4 | `[2]u16 result`: 0 pode sair, 1 espere 10 s | packetdb | `clif_disconnect_ack` `clif.cpp:11434` |
| S→C | `0x0AC7` | ZC_NPCACK_SERVERMOVE | 156 | Troca de map-server (warp para mapa em outro servidor): mesmo layout de `0x0AC5`, reconectar com `0x0436` | `packets.hpp:715` | `clif_changemapserver` `clif.cpp:2169` |
| S→C | `0x0091` | ZC_NPCACK_MAPMOVE | 22 | Troca de mapa no mesmo servidor: carregar novo mapa e mandar `0x007D` de novo | `packets.hpp:696-702` | `clif_changemap` |

Não existe um pacote de "pronto" vindo do servidor depois do `0x02EB`: quem avança é o cliente, mandando `0x007D` quando terminar de carregar o mapa.

## Layouts

### C→S `0x0436` CZ_ENTER2 (23)
| Off | Tipo | Campo | Validação (`clif_parse_WantToConnection_sub`, `clif.cpp:10614-10639`) |
|---|---|---|---|
| 0 | u16 | 0x0436 | o tamanho total precisa ser exatamente 23 |
| 2 | u32 | AID | entre `START_ACCOUNT_NUM` e `END_ACCOUNT_NUM` |
| 6 | u32 | CID | do `0x0AC5` (> 0) |
| 10 | u32 | login_id1 | do `0x0AC4` (validado pelo char-server) |
| 14 | u32 | client_tick | tempo do cliente em ms (ex.: `Environment.TickCount`) |
| 18 | u8[4] | desconhecido | envie 0 |
| 22 | u8 | sex | 0 ou 1 |

### S→C `0x02EB` ZC_ACCEPT_ENTER (13)
`[2]u32 startTime [6]u8 posDir[3] [9]u8 xSize [10]u8 ySize [11]u16 font`.
`posDir` decodifica assim (`RBUFPOS`, `clif.cpp:196`):
```
x   = (p[0] << 2) | (p[1] >> 6)
y   = ((p[1] & 0x3F) << 4) | (p[2] >> 4)
dir = p[2] & 0x0F
```
Antes do `0x02EB` o servidor ainda manda `clif_inventory_expansion_info` (`pc.cpp:2238`). O nome do mapa **não** vem aqui: ele veio no `0x0AC5` (`mapname`, ex.: `prontera.gat`).

## Sequência completa no map-server

```
Cliente                                  Map-server                       Char-server
  | TCP connect ip:porta do 0x0AC5            |                                |
  |-- 0x0436 (23) --------------------------->|                                |
  |<-- 0x0283 AID ----------------------------|                                |
  |                                           |-- 0x2AFC valida (chrif) ------>|
  |                                           |<-- 0x2AFD dados do char -------|
  |   (falha) <-- 0x0081 (0/1/8/...) ---------|                                |
  |<-- (info de expansão de inventário) ------|                                |
  |<-- 0x02EB aceito, posição x,y,dir --------|                                |
  |   [Unity carrega a cena do mapa]          |                                |
  |-- 0x007D LoadEndAck --------------------->|                                |
  |<-- dezenas de pacotes: aparência, inventário, status, skills, hotkeys,     |
  |    unidades próximas, propriedades do mapa (ver clif.cpp:10747-10990)      |
  |-- 0x0360 a cada ~10 s ------------------->|                                |
  |<-- 0x007F --------------------------------|                                |
```
O que o servidor envia depois do `0x007D`, na ordem: `clif_parse_LoadEndAck` `src/map/clif.cpp:10747-10990` (aparência, `clif_inventorylist`, carrinho, peso, guilda, `clif_spawn`, party, propriedade do mapa, objetos próximos, pet/homúnculo/mercenário, `clif_skillinfoblock`, hotkeys, EXP, `clif_initialstatus`…). Na Etapa 1 basta **ler e descartar com segurança** tudo isso (usando a tabela de tamanhos do `32-map-servidor-para-cliente.md` + a packetdb) e mostrar o personagem parado no mapa.

## Códigos do `0x0081` SC_NOTIFY_BAN (valem para login, char e map)
Tabela em `src/map/clif.cpp:793-822`:

| Código | Significado | Quem manda e quando |
|---|---|---|
| 0 | BAN_UNFAIR (desconectado) | map: falha na autenticação via char (`chrif.cpp:427`, `:463`, `:733`), mapa de destino inválido (`pc.cpp:2233`), `pc_authfail` (`pc.cpp:2313`) |
| 1 | Servidor fechado | login/char/map: desligando, sem char-server, sem map-server, chrif "server closed" (`chrif.cpp:1176`) |
| 2 | Alguém já logou com este ID | char/map: kick por login duplicado (`chrif.cpp:1177`, `char_logif.cpp:607`) |
| 3 | Timeout / lag excessivo | map: `chrif.cpp:530` |
| 4 | Servidor cheio | map: `chrif.cpp:1178` |
| 5 | Menor de idade | (não usado) |
| 8 | Servidor ainda reconhece sua última conexão | login/char/map: conta ainda online, tente de novo em alguns segundos (`clif.cpp:10716`) |
| 9 | Muitas conexões deste IP | |
| 10 | Tempo pago esgotado | map: `chrif.cpp:1179`, `pc.cpp:14844` |
| 11-14 | Billing (suspenso, mudança, IP errado, PC bang) | não usados |
| 15 | Desconectado por um GM | map: `@kick`, `chrif.cpp:883`, `:1180`, `atcommand.cpp:6859`, `clif.cpp:9568` |
| 16-18, 100-110 | Bloqueios específicos de regiões oficiais | não usados |

## Erros do `0x006A` vindo do map (pacote `0x0436` malformado)
`clif.cpp:10603-10612`: 1 tamanho errado (PACKETVER do cliente diferente!), 2 AID inválido, 3 CID inválido, 6 sexo inválido. Com o sufixo de log "unknown connect packet" no console do servidor. Se aparecer erro 1, confira que você está mandando 23 bytes.

## Keepalive e tempo no map
- O servidor não exige um intervalo exato, mas o socket cai com 60 s sem receber nada (`stall_time`). O cliente oficial manda `0x0360` a cada ~10-12 s; faça o mesmo.
- Se o servidor ficar sem **enviar** nada por `ping_time`, ele manda `0x0B1D`; responda com `0x0B1C` (`clif.cpp:22495-22516`; `ping_time: 20` e `ping_timer_interval` em `conf/battle/client.conf:130-139`).
