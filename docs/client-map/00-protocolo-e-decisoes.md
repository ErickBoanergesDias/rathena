# Protocolo de rede do rAthena e decisões que dependem do PACKETVER

Leia este arquivo antes de escrever qualquer código de rede no Unity. Ele vale para os três servidores (login, char, map).

## 1. PACKETVER usado

| Item | Valor | Onde está |
|---|---|---|
| `PACKETVER` padrão deste fork | **20211103** | `src/config/packets.hpp:16` |
| Tipo de cliente | **RagexeRE** (define `PACKETVER_RE`, porque 20200902 ≤ 20211103 ≤ 20211118) | `src/config/packets.hpp:19-42` |
| `PACKETVER_RE_NUM` | 20211103 (e `PACKETVER_MAIN_NUM` fica indefinido) | `src/config/packets.hpp:33-42` |
| Modo do servidor | Renewal (`#define RENEWAL`) | `src/config/renewal.hpp:24` |
| `MAX_CHARS` (slots) | 15 (PACKETVER ≥ 20180124) | `src/common/mmo.hpp:66-74` |
| `MIN_CHARS` (slots normais) | 15 (VIP desligado, `MAX_CHAR_VIP`=0, `MAX_CHAR_BILLING`=0) | `src/common/mmo.hpp:1185`, `src/config/core.hpp:52-77` |
| Ofuscação de pacotes | Ligada no código, mas as chaves são **0,0,0** para clientes > 20180307, então na prática **não há criptografia** | `src/config/packets.hpp:44-62`, `src/map/clif_obfuscation.hpp:421` |
| Pacotes "shuffled" | Não existem para > 20180307 (opcodes fixos) | `src/map/clif_shuffle.hpp:4723-4762` |
| Pincode | Suportado (≥ 20110309) e **ligado por padrão** (`pincode_enabled: yes`, `pincode_force: yes`) | `src/config/packets.hpp:83`, `conf/char_athena.conf:217-238` |
| Data de exclusão do char | Enviada como **segundos restantes**, não timestamp (`PACKETVER_CHAR_DELETEDATE`) | `src/config/packets.hpp:86` |
| Web server (HTTP) | Habilitado para PACKETVER > 20200300 (emblemas, configs do usuário). Não é necessário para logar | `src/config/packets.hpp:92`, `src/web/` |

> **Regra de ouro:** o cliente Unity tem que "fingir" ser um cliente 2021-11-03 RE. Todo tamanho de pacote nestes documentos foi calculado com esse valor. Se um dia você mudar o PACKETVER (em `src/custom/defines_pre.hpp`), regenere os catálogos com `docs/client-map/tools/gen_map_catalog.sh <novo>` e revise `packets/10-login.md` e `packets/20-char.md` (os `#if PACKETVER` estão indicados lá).

### Decisões que dependem do PACKETVER (já resolvidas para 20211103)

| Assunto | Com 20211103 | Se fosse mais antigo |
|---|---|---|
| Aceite do login | `0x0AC4` (64 + 160·n bytes, tem token web de 17 bytes) | `0x0069` (47 + 32·n) antes de 20170315 |
| Recusa do login | `0x083E` (26 bytes, erro `uint32`) | `0x006A` (23 bytes, erro `uint8`) antes de 2012 |
| Criar personagem | `0x0A39` (36 bytes, envia job e sexo; stats todos = 1) | `0x0970` (2012-2015) ou `0x0067` (com STR/AGI/...) |
| Personagem criado | `0x0B6F` (177 bytes) | `0x006D` |
| Lista paginada de chars | `0x0B72` | `0x099D` |
| Mover slot (resposta) | `0x0B70` | `0x08D5` |
| Ir para o map-server | `0x0AC5` (156 bytes, tem campo `domain`) | `0x0071` (28 bytes) |
| `CHARACTER_INFO` | **175 bytes** (HP/SP em `int64`, EXP em `int64`) | menor nas versões antigas |
| Entrar no mapa | `0x0436` com **23 bytes** (sexo no offset 22) | `0x0436` com 19 bytes antes de 20211103 |
| Aceite no mapa | `0x02EB` (13 bytes) | `0x0A18` (2014-10 a 2016-03) ou `0x0073` |
| Pincode passou | estado `0` (botão de pincode removido em ≥ 20180124) | estado `7` |

## 2. Formato de fio (wire format)

- **TCP puro**, sem TLS. Cada servidor escuta numa porta própria: login `6900` (`conf/login_athena.conf:14`), char `6121` (`conf/char_athena.conf:40`), map `5121` (`conf/map_athena.conf:36`).
- **Little-endian** em todos os inteiros, structs `#pragma pack(1)` (sem padding). Veja `src/common/packets.hpp:21-29`.
- Todo pacote começa com `uint16 packetType` (opcode).
- **Tamanho fixo**: o tamanho é conhecido pelo opcode (tabelas nestes documentos).
- **Tamanho variável**: logo após o opcode vem `int16 packetLength` = tamanho **total** do pacote, incluindo os 4 bytes do cabeçalho.
- **Strings** são arrays de tamanho fixo, preenchidas com `\0` (ex.: nome = 24 bytes, `NAME_LENGTH` em `src/common/mmo.hpp:154`; mapa = 16 bytes, `MAP_NAME_LENGTH_EXT` em `src/common/mmo.hpp:164`, ex.: `prontera.gat`). Encoding: bytes crus (o cliente oficial usa a codepage do Windows; use `Encoding.GetEncoding(1252)` ou ASCII no começo).
- **IP** em `AC_ACCEPT_LOGIN` e `HC_NOTIFY_ZONESVR` vem em ordem de rede: os 4 bytes já estão na ordem `a.b.c.d` (`htonl`). **Porta** vem em little-endian normal (`ntows(htons(port))`, ver comentário "[!] LE byte order here [!]" em `src/login/loginclif.cpp:138` e `src/char/char_clif.cpp:910`).
- Posição no mapa (ex.: `ZC_ACCEPT_ENTER.posDir`) é compactada em 3 bytes: `x` 10 bits, `y` 10 bits, `dir` 4 bits. Codificação em `src/map/clif.cpp:172-177` (`WBUFPOS`), decodificação em `src/map/clif.cpp:196` (`RBUFPOS`).

### Armadilhas que derrubam a conexão

1. **Envie cada pacote inteiro numa única escrita.** O map-server desconecta se o pacote chegar incompleto (`src/map/clif.cpp:25767-25774`). O login/char também (`PacketDatabase::handle`, `src/common/packets.hpp:701-757`).
2. **Opcode desconhecido = desconexão imediata** nos três servidores (`src/common/packets.hpp:714-718`, `src/map/clif.cpp:25725-25752`).
3. **Inatividade de 60 s fecha o socket** (`stall_time: 60`, `conf/packet_athena.conf:22`, `src/common/socket.cpp:1019`). Mande keepalive: login `0x0200`, char `0x0187` a cada ~12 s, map `0x0360` (pedido de tempo) periodicamente.
4. **Respostas sem cabeçalho**: logo após `0x0065` o char-server manda **4 bytes crus** com o account id (sem opcode) (`src/char/char_clif.cpp:850-853`). O leitor do Unity precisa tratar isso como caso especial.
5. No map-server, antes de entrar no mapa só são processados `0x0436` (sem sessão) e `0x007D` (sessão sem mapa). Qualquer outro pacote é ignorado (`src/map/clif.cpp:25787-25794`).
6. Proteção anti-flood/DDoS e IP rules (`conf/packet_athena.conf:24-50`): reconectar muitas vezes por segundo pode bloquear o IP.

## 3. Configurações do servidor que mudam o comportamento do cliente

| Config | Padrão | Efeito no cliente | Arquivo:linha |
|---|---|---|---|
| `new_account` | `no` | Se `yes`, logar com usuário `nome_M` ou `nome_F` cria a conta (útil para testes) | `conf/login_athena.conf:56`, lógica em `src/login/login.cpp:304-324` |
| `use_MD5_passwords` | `no` | Se `yes`, os pacotes de login com MD5 (`0x01DD`, `0x01FA`, `0x027C`) são recusados com erro 3 | `conf/login_athena.conf:118`, `src/login/loginclif.cpp:312-315` |
| `client_hash_check` | `off` | Se ligado, exige `0x0204` (hash do exe) antes do login, senão erro 5 | `conf/login_athena.conf:154`, `src/login/login.cpp:358-388` |
| `ipban_enable` / `dynamic_pass_failure_ban` | `yes` | Muitas senhas erradas banem o IP (erro 3 já na conexão) | `conf/login_athena.conf:131`, `src/login/loginclif.cpp:520-531` |
| `use_web_auth_token` | `yes` | Preenche o token de 17 bytes em `0x0AC4` | `conf/login_athena.conf:158` |
| `usercount_*` | 200/500/1000 | O campo `users` da lista de servidores vira cor (0 verde … 3 roxo, 4 sem contagem) | `src/login/login.cpp:465-481` |
| `pincode_enabled` / `pincode_force` | `yes`/`yes` | O cliente **precisa** tratar a tela de PIN (pacotes `0x08B8`-`0x08C5`). Para começar, desligue em `conf/import/char_conf.txt` | `conf/char_athena.conf:217-238` |
| `char_new` | `yes` | Se `no`, criação é recusada (`0x006E` erro 0xFF) | `conf/char_athena.conf:88` |
| `char_name_min_length` / `char_name_option` | 4 / 1 | Regras de nome do personagem | `conf/char_athena.conf:149-160` |
| `char_del_delay` / `char_del_option` / `char_del_restriction` | 86400 / 2 / 3 | Exclusão em 2 etapas com espera de 24 h, confirmação por data de nascimento, bloqueia se em party/guild | `conf/char_athena.conf:171-195` |
| `char_move_enabled` etc. | `yes` | Permite mover personagem de slot (`0x08D4`) | `conf/char_athena.conf:247-255` |
| `start_point` / `start_items` / `start_zeny` | iz_int… | Onde o personagem novo nasce | `conf/char_athena.conf:115-129` |
| `max_connect_user` / `char_maintenance` | -1 / 0 | Recusa entrada no char (`0x006C` erro 0) | `conf/char_athena.conf:84-95` |
| `subnet_athena.conf` | — | Qual IP o servidor anuncia ao cliente (LAN vs WAN). Se o Unity recebe um IP errado em `0x0AC4`/`0x0AC5`, é aqui | `conf/subnet_athena.conf` |

Para mudar uma config sem mexer no original, crie o arquivo correspondente em `conf/import/` (modelos em `conf/import-tmpl/`).
