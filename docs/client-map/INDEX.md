# INDEX: mapa do rAthena para o cliente Unity

> **Para o Claude (ou pessoa) que abrir isto depois:** não releia o repositório inteiro. Siga o "Como usar" abaixo, abra só o arquivo da tabela que responde a sua pergunta e vá direto ao `arquivo:linha`. Quando ler algo novo, atualize a coluna **Status** e acrescente as linhas importantes.
>
> Linhas conferidas no commit `1c33058` (2026-12-03) do fork. Se o upstream for atualizado, os números podem andar alguns pontos; procure pelo nome da função com `grep -n`.

## Como usar (ordem de leitura)

1. **Sempre**: [`00-protocolo-e-decisoes.md`](00-protocolo-e-decisoes.md) — PACKETVER 20211103, formato de fio, armadilhas que derrubam a conexão, configs que mudam o comportamento.
2. **Visão geral**: [`01-fluxo-de-entrada.md`](01-fluxo-de-entrada.md) — diagrama login → char → map e quais chaves guardar.
3. **Implementando um pacote**: abra o arquivo do servidor em `packets/` e procure o opcode.
4. **Acompanhar o trabalho**: [`PROGRESS.md`](PROGRESS.md) — roteiro passo a passo; marque ☑ ao concluir.
5. **Mudou o PACKETVER?** Rode `docs/client-map/tools/gen_map_catalog.sh <PACKETVER>` e revise os `#if PACKETVER` citados em `packets/10-login.md` e `packets/20-char.md`.

### Receitas rápidas de busca
| Quero saber… | Faça |
|---|---|
| O layout de um pacote de login/char | `grep -n "HEADER_<NOME>\|0x<opcode>" src/common/packets.hpp` |
| O layout de um pacote do map | `grep -n "DEFINE_PACKET_HEADER(<NOME>" src/map/packets.hpp src/map/packets_struct.hpp` (pode haver várias versões em `#if PACKETVER`) |
| O tamanho que o map **espera receber** | coluna Tam em `packets/31-map-cliente-para-servidor.md` (vem de `clif_packetdb.hpp`/`clif_shuffle.hpp`) |
| Quem envia um pacote do map e o que significa cada campo | coluna "Enviado por" em `packets/32-map-servidor-para-cliente.md` → abra a função em `src/map/clif.cpp` |
| Como o servidor trata um pacote do cliente | coluna "Handler" → `src/map/clif.cpp:<linha>` |
| Mensagem de erro de login em texto | `conf/msg_conf/login_msg.conf` (0-22) |
| Um opcode montado à mão (sem struct) | `grep -n "0x<opcode>" src/map/clif.cpp` |

## Documentos desta pasta

| Arquivo | Conteúdo | Status |
|---|---|---|
| [`00-protocolo-e-decisoes.md`](00-protocolo-e-decisoes.md) | PACKETVER, wire format, armadilhas, configs | ✅ completo |
| [`01-fluxo-de-entrada.md`](01-fluxo-de-entrada.md) | Fluxo login→char→map, tokens, falhas TCP | ✅ completo |
| [`packets/10-login.md`](packets/10-login.md) | 16 pacotes do login (11 C→S, 5 S→C), layouts, códigos de recusa | ✅ completo |
| [`packets/20-char.md`](packets/20-char.md) | 38 pacotes do char (17 C→S, 21 S→C), `CHARACTER_INFO`, PIN, criação/exclusão | ✅ completo |
| [`packets/30-map-entrada.md`](packets/30-map-entrada.md) | Entrada no mapa, keepalive, desconexão, tabela de códigos do `0x0081` | ✅ completo |
| [`packets/31-map-cliente-para-servidor.md`](packets/31-map-cliente-para-servidor.md) | 287 opcodes preferidos + 117 aliases legados aceitos pelo map (gerado) | ✅ gerado, resumo (Etapa 2) |
| [`packets/32-map-servidor-para-cliente.md`](packets/32-map-servidor-para-cliente.md) | 372 pacotes ZC com struct + 487 opcodes só com tamanho (gerado) | ✅ gerado, resumo (Etapa 2) |
| [`packets/40-inter-servidor.md`](packets/40-inter-servidor.md) | Pacotes entre servidores (não implementar) | ✅ resumo |
| [`tools/gen_map_catalog.sh`](tools/gen_map_catalog.sh) + [`tools/mkmap.py`](tools/mkmap.py) | Regera os catálogos 31/32 compilando os headers com o PACKETVER | ✅ |

### Contagem total de pacotes cliente ↔ servidor (PACKETVER 20211103)
| Servidor | Cliente → Servidor | Servidor → Cliente |
|---|---|---|
| Login | 11 | 5 |
| Char | 17 | 20 + 1 resposta crua (AID) |
| Map | 287 preferidos (+117 aliases legados) | 372 com struct + 487 opcodes antigos/manuais na packetdb |

## Legenda de status
- ✅ **lido**: lido com atenção; as linhas citadas foram conferidas.
- 🟡 **parcial**: só as partes citadas foram lidas.
- ⬜ **pendente**: ainda não lido; a descrição vem do nome/estrutura.

## Mapa do repositório

### Raiz
| Caminho | O que é | Status |
|---|---|---|
| `src/` | Código C++ dos 4 servidores + bibliotecas comuns | 🟡 |
| `conf/` | Configuração em texto (`*.conf`) e YAML. Sobrescreva em `conf/import/` (modelos em `conf/import-tmpl/`) | 🟡 |
| `db/` | Bancos YAML do jogo: itens, monstros, skills, jobs (`db/re/` renewal, `db/pre-re/`). `db/map_index.txt` = id↔nome dos mapas | ⬜ |
| `npc/` | Scripts de NPC (cidades, warps, quests, monstros) | ⬜ |
| `sql-files/` | Esquema do banco: `main.sql` (contas `login`, `char`, inventário…), `logs.sql`, `web.sql` | ⬜ |
| `doc/` | Documentação oficial: `packet_interserv.txt` (pacotes entre servidores), `packet_struct_notation.md`, `script_commands.txt`, `atcommands.txt` | 🟡 |
| `tools/` | Scripts utilitários (mapcache, conversores, docker, CI) | ⬜ |
| `3rdparty/` | Bibliotecas externas (yaml, mysql, httplib, zlib…) | ⬜ não precisa |
| `docs/client-map/` | **Esta documentação** | ✅ |

> O servidor **não** envia gráficos nem dados de mapa ao cliente. O Unity vai precisar ler os arquivos do cliente oficial (GRF: `.gat` altura/células, `.gnd`, `.rsw`, sprites `.spr/.act`) por conta própria. O servidor usa só a grade de células (`db/map_cache.dat`).

### `src/config/` — opções de compilação
| Arquivo:linha | O que define | Status |
|---|---|---|
| `src/config/packets.hpp:16` | `PACKETVER 20211103` | ✅ |
| `src/config/packets.hpp:19-42` | `PACKETVER_RE` / `PACKETVER_RE_NUM` / `PACKETVER_MAIN_NUM` | ✅ |
| `src/config/packets.hpp:44-62` | `PACKET_OBFUSCATION` | ✅ |
| `src/config/packets.hpp:83-92` | Pincode, data de exclusão, vendas, web server por versão | ✅ |
| `src/config/core.hpp:52-77` | `VIP_ENABLE`, `MAX_CHAR_VIP`, `MAX_CHAR_BILLING` | 🟡 |
| `src/config/renewal.hpp:24` | `RENEWAL` | 🟡 |
| `src/custom/defines_pre.hpp` | Onde **você** define um PACKETVER diferente | ⬜ |

### `src/common/` — compartilhado pelos servidores
| Arquivo:linha | O que é | Status |
|---|---|---|
| `src/common/packets.hpp:26-117` | `PACKET` base e `CHARACTER_INFO` (175 bytes) | ✅ |
| `src/common/packets.hpp:119-656` | **Todas as structs/opcodes de login e char** (`CA_*`, `AC_*`, `CH_*`, `HC_*`, `SC_NOTIFY_BAN`, `PING`) | ✅ |
| `src/common/packets.hpp:665-758` | `PacketDatabase` (validação de tamanho; desconecta em opcode/tamanho inválido) | ✅ |
| `src/common/mmo.hpp:64-74` | `MAX_CHARS` | ✅ |
| `src/common/mmo.hpp:120-166` | `WEB_AUTH_TOKEN_LENGTH`, `NAME_LENGTH`, `PASSWD_LENGTH`, `MAP_NAME_LENGTH(_EXT)`, `PINCODE_LENGTH` | ✅ |
| `src/common/mmo.hpp:1044` | `JOB_SUMMONER = 4218` (enum de jobs ao redor) | 🟡 |
| `src/common/mmo.hpp:1116-1119` | `SEX_FEMALE=0`, `SEX_MALE=1`, `SEX_SERVER` | ✅ |
| `src/common/mmo.hpp:1185` | `MIN_CHARS` | ✅ |
| `src/common/socket.cpp:238`, `:1019` | `stall_time` (timeout de 60 s) | ✅ |
| `src/common/socket.cpp:374`, `:895` | `recv_to_fifo`, `do_sockets` (loop de rede) | ⬜ |
| `src/common/socket.hpp:207-225` | `socket_send` (envia struct inteira) | 🟡 |
| `src/common/mapindex.cpp` | Nome do mapa ↔ índice | ⬜ |
| demais (`db.cpp`, `sql.cpp`, `timer.cpp`, `strlib.cpp`, `md5calc.cpp`, `random.cpp`, `core.cpp`…) | infraestrutura | ⬜ não precisa |

### `src/login/` — login server (porta 6900)
| Arquivo:linha | O que é | Status |
|---|---|---|
| `src/login/loginclif.cpp:34-41` | Envia `0x0081` | ✅ |
| `src/login/loginclif.cpp:47-168` | `logclif_auth_ok`: checagens finais e monta `0x0AC4` | ✅ |
| `src/login/loginclif.cpp:170-237` | `logclif_auth_failed`: `0x083E` + tabela de códigos | ✅ |
| `src/login/loginclif.cpp:245-387` | Handlers: keepalive, hash do exe, login texto/MD5/SSO, salt | ✅ |
| `src/login/loginclif.cpp:397-461` | Registro de char-server (`0x2710`, interno) | ✅ |
| `src/login/loginclif.cpp:463-481` | OTP stub (`0x0ACF` → `0x0AE3`) | ✅ |
| `src/login/loginclif.cpp:483-498` | **Tabela de pacotes aceitos do cliente** | ✅ |
| `src/login/loginclif.cpp:506-554` | `logclif_parse` (IP ban antes de qualquer pacote) | ✅ |
| `src/login/login.cpp:224-280` | Criação de conta `_M/_F` (`login_mmo_auth_new`) | ✅ |
| `src/login/login.cpp:296-415` | `login_mmo_auth`: **todas as regras de recusa** | ✅ |
| `src/login/login.cpp:425-463` | Checagem de senha (texto, MD5 modo 1 e 2) | ✅ |
| `src/login/login.cpp:465-481` | Cor de lotação do servidor | ✅ |
| `src/login/login.hpp:35-73` | `PASSWORDENC`, `login_session_data`, `mmo_char_server` (tipos de servidor) | ✅ |
| `src/login/login.hpp:81-123` | `Login_Config` (todas as opções) | ✅ |
| `src/login/loginchrif.cpp:776-830` | Pacotes vindos do char (interno) | 🟡 |
| `src/login/account.cpp`, `ipban.cpp`, `loginlog.cpp` | Banco de contas, IP ban, log | ⬜ |

### `src/char/` — char server (porta 6121)
| Arquivo:linha | O que é | Status |
|---|---|---|
| `src/char/char_clif.cpp:32-45` | Cidades oferecidas quando o mapa está offline | ✅ |
| `src/char/char_clif.cpp:58-144` | Mover slot | ✅ |
| `src/char/char_clif.cpp:146-388` | Pincode (estado, checar, criar, trocar, regras) | ✅ |
| `src/char/char_clif.cpp:393-490` | Lista de personagens (`0x082D`, `0x006B`, `0x09A0`, `0x0B72`) | ✅ |
| `src/char/char_clif.cpp:492-520` | `0x0081` no char + tabela | ✅ |
| `src/char/char_clif.cpp:522-780` | Exclusão em 2 etapas | ✅ |
| `src/char/char_clif.cpp:821-891` | **`0x0065` entrada no char** (resposta crua de 4 bytes) | ✅ |
| `src/char/char_clif.cpp:893-1072` | Lista paginada, `0x0AC5`, mapas acessíveis | ✅ |
| `src/char/char_clif.cpp:1074-1206` | Seleção de personagem | ✅ |
| `src/char/char_clif.cpp:1208-1328` | Criação de personagem | ✅ |
| `src/char/char_clif.cpp:1330-1391` | Exclusão antiga | ✅ |
| `src/char/char_clif.cpp:1393-1583` | Keepalive, renomear, chars bloqueados | ✅ |
| `src/char/char_clif.cpp:1585-1617` | `0x006C` e **tabela de pacotes aceitos** | ✅ |
| `src/char/char_clif.cpp:1624-1718` | `chclif_parse` (bloqueio por PIN) | ✅ |
| `src/char/char.cpp:910-1021` | `char_mmo_chars_fromsql` (carrega a lista) | 🟡 |
| `src/char/char.cpp:1334-1388` | Validação de nome | ✅ |
| `src/char/char.cpp:1394-1525` | `char_make_new_char` (regras de criação) | ✅ |
| `src/char/char.cpp:1545-1756` | `char_delete` | 🟡 |
| `src/char/char.cpp:1774-1872` | `char_mmo_char_tobuf` (preenche `CHARACTER_INFO`) | ✅ |
| `src/char/char.cpp:1976-2006` | `char_auth_ok` | ✅ |
| `src/char/char.cpp:2138-2190` | Comparar e desembaralhar PIN | ✅ |
| `src/char/char.hpp:43-61`, `:112-130` | Enums de exclusão e de estado do PIN | ✅ |
| `src/char/char_logif.cpp:52-88` | Decide qual estado de PIN enviar | ✅ |
| `src/char/char_logif.cpp:292-371` | Resposta do login (ok/falha) e dados da conta → envia lista | ✅ |
| `src/char/char_logif.cpp:565-616` | Ban e kick vindos do login | ✅ |
| `src/char/char_mapif.cpp`, `inter.cpp`, `int_*.cpp` | Comunicação com map e "inter-server" (party, guild, storage…) | ⬜ |

### `src/map/` — map server (porta 5121), Etapa 2
| Arquivo:linha | O que é | Status |
|---|---|---|
| `src/map/clif.cpp` (25 898 linhas) | **Toda a interface com o cliente** | 🟡 |
| `src/map/clif.cpp:172-212` | Codificação de posição (`WBUFPOS`, `RBUFPOS`) | ✅ |
| `src/map/clif.cpp:476` | `clif_send` (para quem enviar: SELF, AREA, PARTY…) | ⬜ |
| `src/map/clif.cpp:753-870` | `clif_authok`, `clif_authrefuse`, `clif_authfail_fd` (+ tabela do `0x0081`), `clif_charselectok` | ✅ |
| `src/map/clif.cpp:1040-1400` | Aparição de unidades (idle/spawn/walking) | ⬜ |
| `src/map/clif.cpp:2052-2175` | Andar, trocar de mapa/servidor | 🟡 |
| `src/map/clif.cpp:3061`, `:3636`, `:4122`, `:5695` | Inventário, status, status inicial, skills | ⬜ |
| `src/map/clif.cpp:10614-10740` | **Entrada no map (`0x0436`)** | ✅ |
| `src/map/clif.cpp:10747-10990` | **LoadEndAck: tudo que é enviado ao entrar** | 🟡 |
| `src/map/clif.cpp:11188-11210` | Tempo (`0x0360`/`0x007F`) | ✅ |
| `src/map/clif.cpp:11378` | Andar (`clif_parse_WalkToXY`) | ⬜ |
| `src/map/clif.cpp:11428-11465` | Sair do jogo | ✅ |
| `src/map/clif.cpp:11838-11860` | Renascer / voltar à seleção | ✅ |
| `src/map/clif.cpp:22477-22516` | Ping do servidor | ✅ |
| `src/map/clif.cpp:25665-25800` | **`clif_parse`**: validação de opcode/tamanho, ofuscação | ✅ |
| `src/map/clif.cpp:25806-25850` | Carga da packetdb (última definição vence) | ✅ |
| `src/map/clif_packetdb.hpp` (2048 linhas) | Tamanhos e handlers de entrada, cumulativo por versão | ✅ processado pelo gerador |
| `src/map/clif_shuffle.hpp:4723-4762` | Opcodes de entrada para clientes > 2018-03-07 | ✅ |
| `src/map/clif_obfuscation.hpp:421` | Chaves 0 para > 2018-03-07 | ✅ |
| `src/map/packets.hpp`, `src/map/packets_struct.hpp` | Structs ZC/CZ por versão | ✅ processado pelo gerador |
| `src/map/pc.cpp:2080-2250` | `pc_authok` (posiciona o jogador e chama `clif_authok`) | 🟡 |
| `src/map/chrif.cpp:627-740`, `:1170-1185` | Autenticação via char e motivos de kick | 🟡 |
| `src/map/unit.cpp`, `path.cpp` | Movimento, pathfinding (importante para o Unity prever caminho) | ⬜ |
| `src/map/status.cpp`, `battle.cpp`, `skill.cpp` | Atributos, dano, habilidades | ⬜ |
| `src/map/npc.cpp`, `script.cpp` | NPCs e linguagem de script (diálogos `0x00B4`, menus…) | ⬜ |
| `src/map/itemdb.cpp`, `storage.cpp`, `trade.cpp`, `vending.cpp` | Itens, armazém, troca, lojas | ⬜ |
| `src/map/party.cpp`, `guild.cpp`, `clan.cpp`, `chat.cpp`, `channel.cpp` | Social | ⬜ |
| `src/map/mob.cpp`, `pet.cpp`, `homunculus.cpp`, `mercenary.cpp`, `elemental.cpp` | Monstros e companheiros | ⬜ |
| `src/map/atcommand.cpp` | Comandos `@` de GM (úteis para testar o cliente) | ⬜ |

### `src/web/` — web server HTTP (porta 8888)
| Arquivo | O que é | Status |
|---|---|---|
| `src/web/web.cpp`, `auth.cpp` | Servidor HTTP; autentica com o token de `0x0AC4` | ⬜ |
| `*_controller.cpp` | Emblemas de guilda, configs do usuário/char, party booking, lojas | ⬜ (opcional) |

### `conf/` relevantes para o cliente
| Arquivo:linha | O que é | Status |
|---|---|---|
| `conf/login_athena.conf` (14, 56, 118, 122-131, 154, 158) | Porta, auto-registro, MD5, cores, IP ban, hash, token | ✅ |
| `conf/char_athena.conf` (15, 40, 84-95, 115-129, 149-255) | Nome/porta, manutenção, ponto inicial, nome, exclusão, PIN, mover slot | ✅ |
| `conf/map_athena.conf` (28, 36) | Porta do char e do map | 🟡 |
| `conf/packet_athena.conf:22-50` | `stall_time`, IP rules, DDoS | ✅ |
| `conf/subnet_athena.conf` | IP anunciado ao cliente (LAN/WAN) | ⬜ |
| `conf/battle/client.conf:130-139` | Ping do map | ✅ |
| `conf/msg_conf/login_msg.conf` | Textos dos códigos de login | ✅ |
| `conf/battle/*.conf` | Regras do jogo (Etapa 2) | ⬜ |

## Histórico de leitura
| Data | Quem | O que foi lido/gerado |
|---|---|---|
| 2026-12-06 | Claude (thread "Mapear rAthena para cliente Unity") | config/packets, common/packets, login inteiro (clif + auth), char_clif inteiro, partes de char.cpp/char_logif, entrada/saída do map em clif.cpp, geração dos catálogos 31/32 |
