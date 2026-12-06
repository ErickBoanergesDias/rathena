# Guia de estudo do rAthena

Guia em português para quem quer **aprender com a arquitetura do rAthena** (servidor de MMORPG em C++) e aplicar as ideias em um jogo próprio.

Tudo aqui foi tirado da leitura do código deste repositório. Referências como `src/login/loginclif.cpp:47` apontam o arquivo e a linha (aproximada) no commit em que o guia foi escrito. Trechos de código e de configuração são cópias reais. Quando um exemplo é **didático** (inventado por este guia), isso vem marcado.

> Nota: o rAthena foi feito para o cliente do Ragnarok Online. Muita coisa (pacotes, IDs, sprites) está presa a esse cliente. O valor para um jogo próprio está nos **padrões de arquitetura**, não em copiar os protocolos.

## Sumário

1. [Visão geral das três peças](#1-visão-geral-das-três-peças)
2. [Como login, char e map conversam](#2-como-login-char-e-map-conversam)
3. [O sistema de batalha (`battle.cpp`)](#3-o-sistema-de-batalha-battlecpp)
4. [Criando NPCs, itens e monstros](#4-criando-npcs-itens-e-monstros)
5. [Lições para o seu jogo](#5-lições-para-o-seu-jogo)
6. [Mapa de arquivos para continuar estudando](#6-mapa-de-arquivos-para-continuar-estudando)

---

## 1. Visão geral das três peças

O rAthena divide o servidor em **três processos** independentes, cada um com uma responsabilidade clara:

| Processo | Pasta | Responsabilidade | Porta padrão |
|---|---|---|---|
| **login-server** | `src/login/` | Autentica contas, emite as credenciais de sessão (`login_id1`/`login_id2`), lista os char-servers disponíveis | 6900 |
| **char-server** | `src/char/` | Guarda e carrega personagens (SQL), grupos, guildas, correio, storage; faz a ponte entre login e map | 6121 |
| **map-server** | `src/map/` | Roda o mundo: mapas, monstros, NPCs, combate, scripts, cliente conectado | 5121 |

As portas vêm de `conf/login_athena.conf` (`login_port: 6900`), `conf/char_athena.conf` (`char_port: 6121`) e `conf/map_athena.conf` (`map_port: 5121`).

O que cada processo guarda **na memória** é importante:

- O **login-server** só sabe de contas e de "quem acabou de logar" (a tabela `auth_node`, temporária).
- O **char-server** é a **única fonte de verdade** dos dados persistentes de personagem. O map-server nunca grava direto no SQL de personagem: ele manda o personagem inteiro para o char-server salvar.
- O **map-server** guarda o estado volátil e quente (posição, HP, status, monstros vivos). É o que mais escala horizontalmente: o char-server aceita mais de um (`MAX_MAP_SERVERS 2` em `src/char/char.hpp:212`, `MAX_SERVERS 5` para char-servers no login em `src/login/login.hpp:62`).

```
                    ┌──────────────┐
   cliente ───────► │ login-server │◄──────── char-server (conexão permanente)
   (1) login        └──────────────┘                ▲  │
                                                    │  ▼
   cliente ───────► ┌──────────────┐ ◄──────── map-server (conexão permanente)
   (2) escolhe      │ char-server  │
   personagem       └──────────────┘
                                         ┌────────────┐
   cliente ───────────────────────────►  │ map-server │  (3) jogo de fato
                                         └────────────┘
```

O **cliente** fala com cada servidor em sequência (login → char → map). Já os **servidores falam entre si por conexões permanentes** (char→login, map→char), e o map-server **nunca fala direto com o login-server**: tudo passa pelo char-server.

---

## 2. Como login, char e map conversam

### 2.1 Infraestrutura comum

Os três usam a mesma camada de rede em `src/common/socket.cpp`: um loop de eventos com buffers de leitura/escrita por conexão (`fd`) e uma função de *parse* associada a cada sessão (`session[fd]->func_parse`). Os macros que aparecem em todo lugar:

- `RFIFOW(fd, pos)`, `RFIFOL`, `RFIFOB`: lê 2, 4 ou 1 byte do buffer de entrada na posição `pos`.
- `RFIFOREST(fd)`: quantos bytes já chegaram. Se for menos do que o pacote precisa, o parser retorna 0 e espera mais dados (TCP é um fluxo, não mensagens).
- `RFIFOSKIP(fd, n)`: consome `n` bytes.
- `WFIFOHEAD`/`WFIFOW`/`WFIFOSET`: reserva, escreve e envia.

Todo pacote **começa com um `uint16` de opcode** (o ID do pacote), seguido de um corpo de tamanho fixo ou, se variável, de um `uint16` de tamanho logo depois do opcode.

Existem dois "dialetos":

1. **Pacotes cliente↔servidor**: IDs do protocolo do cliente do RO (ex.: `0x65`, `0x436`). Estão sendo migrados para *structs* tipadas (`PACKET_CA_LOGIN`, `PACKET_CH_SELECT_CHAR` etc.) registradas por `this->add(HEADER_..., sizeof(...), handler)`, como em `src/login/loginclif.cpp:486` e `src/char/char_clif.cpp:1598`.
2. **Pacotes servidor↔servidor** (internos): IDs da faixa `0x2710–0x2742` (login↔char), `0x2af8–0x2b2f` (char↔map) e `0x3000–0x38ff` (inter-server, ver 2.6). São posições de bytes escritas à mão.

A nomenclatura dos arquivos ajuda a navegar. O sufixo diz **com quem** aquele arquivo fala:

| Sufixo | Significa | Exemplos |
|---|---|---|
| `*clif` | *client interface*: fala com o cliente do jogo | `loginclif.cpp`, `char_clif.cpp`, `clif.cpp` |
| `*chrif` / `*logif` / `*mapif` | fala com o char-server / login-server / map-server | `loginchrif.cpp` (login→char), `char_logif.cpp` (char→login), `char_mapif.cpp` (char→map), `chrif.cpp` (map→char) |
| `*cnslif` | interface de console | `logincnslif.cpp` |
| `intif` / `int_*` | serviços "inter-server" (guilda, party, correio...) | `intif.cpp` (map), `inter.cpp` + `int_guild.cpp` (char) |

### 2.2 Passo 1: o char-server se registra no login-server

O char-server, ao subir, abre uma conexão com o login-server e **tenta de novo a cada 10 s** se ela cair (`chlogif_check_connect_logserver` em `src/char/char_logif.cpp:809`, via `add_timer_interval(... 10 * 1000)`). O primeiro pacote é o `0x2710`:

```cpp
// src/char/char_logif.cpp:824
WFIFOHEAD(login_fd,86);
WFIFOW(login_fd,0) = 0x2710;
memcpy(WFIFOP(login_fd,2), charserv_config.userid, 24);
memcpy(WFIFOP(login_fd,26), charserv_config.passwd, 24);
WFIFOL(login_fd,50) = 0;
WFIFOL(login_fd,54) = htonl(charserv_config.char_ip);
WFIFOW(login_fd,58) = htons(charserv_config.char_port);
memcpy(WFIFOP(login_fd,60), charserv_config.server_name, 20);
WFIFOW(login_fd,80) = 0;
WFIFOW(login_fd,82) = charserv_config.char_maintenance;
WFIFOW(login_fd,84) = charserv_config.char_new_display;
WFIFOSET(login_fd,86);
```

**Ponto de design interessante:** o char-server se autentica como se fosse uma *conta de jogador especial*. O login-server (`logclif_parse_reqcharconnec`, `src/login/loginclif.cpp:397`) chama o mesmo `login_mmo_auth(sd, true)` das contas normais e só aceita se a conta tiver **sexo `'S'` (server)**:

```cpp
// src/login/loginclif.cpp:430
result = login_mmo_auth(sd, true);
if( global_core->is_running() &&
    result == -1 &&
    sd->sex == 'S' &&
    sd->account_id < ARRAYLENGTH(ch_server) &&
    !session_isValid(ch_server[sd->account_id].fd) )
```

Isto é: o `account_id` da conta-servidor vira o **índice do slot** do char-server. Por isso, no `conf/char_athena.conf`, `userid: s1` / `passwd: p1` corresponde a uma conta `s1` na tabela de contas com sexo `S`. Se aceito, o login-server troca o parser da conexão (`session[fd]->func_parse = logchrif_parse`), marca `flag.server = 1`, amplia os buffers (`FIFOSIZE_SERVERLINK`) e responde `0x2711` com status 0. Se recusado, responde `0x2711` com status 3.

Inversamente, o login-server **rejeita** que um cliente comum entre numa conta de servidor (`login.cpp:~314`: *"Connection refused: ip %s tried to log into server account"*).

Depois disso, o char-server fica conectado e responde a um laço de comandos em `logchrif_parse` (`src/login/loginchrif.cpp:777`): um `switch` por opcode (`0x2712` autenticar, `0x2714` contagem de usuários, `0x2716` dados da conta, `0x272b` marcar conta online...).

### 2.3 Passo 2: o cliente faz login

1. O cliente conecta na porta 6900 e envia `CA_LOGIN` (usuário + senha, há variantes MD5, SSO etc.).
2. `login_mmo_auth` (`src/login/login.cpp:296`) valida em sequência: criação automática de conta com sufixo `_M`/`_F` (se `new_account_flag` estiver ligado), conta existe?, senha correta?, conta expirada?, banida?, estado diferente de 0?, hash do cliente (se habilitado). Cada falha retorna um código (0 = ID inexistente, 1 = senha errada, 2 = expirada, 6 = banido, ...).
3. Se tudo passou, o login-server **gera dois números aleatórios de sessão** e registra a conta como logada:

```cpp
// src/login/login.cpp (final de login_mmo_auth)
sd->account_id = acc.account_id;
sd->login_id1 = rnd_value(1u, UINT32_MAX);
sd->login_id2 = rnd_value(1u, UINT32_MAX);
...
return -1; // account OK
```

4. `logclif_auth_ok` (`src/login/loginclif.cpp:47`) faz as checagens finais: servidor está rodando? há grupo mínimo para conectar? existe algum char-server online? A conta já está logada em outro lugar? (nesse caso manda `0x2734` aos char-servers para derrubar a sessão antiga e responde "server still recognizes your last login").
5. Se passou, devolve ao cliente o pacote `AC_ACCEPT_LOGIN` com `login_id1`, `login_id2`, `AID` e **a lista de char-servers** (IP + porta de cada um). O login-server também guarda um `auth_node` temporário.

> **Padrão a copiar:** o login-server não entrega "token JWT". Ele entrega um **par de números aleatórios** que só tem sentido se o servidor seguinte confirmar com o login-server. Isso é um *ticket de uso único* validado por consulta (veja 2.4).

### 2.4 Passo 3: o cliente entra no char-server (validação cruzada)

O cliente desconecta do login e conecta no char-server (IP/porta recebidos) enviando o pacote `0x65` (`chclif_parse_reqtoconnect`, `src/char/char_clif.cpp:821`) com `account_id`, `login_id1`, `login_id2` e sexo. O char-server **não confia no cliente**: cria uma sessão ainda "não autenticada" (`sd->auth = false`) e **pergunta ao login-server**:

```cpp
// src/char/char_clif.cpp:866
WFIFOW(login_fd,0) = 0x2712; // ask login-server to authentify an account
WFIFOL(login_fd,2) = sd->account_id;
WFIFOL(login_fd,6) = sd->login_id1;
WFIFOL(login_fd,10) = sd->login_id2;
WFIFOB(login_fd,14) = sd->sex;
WFIFOL(login_fd,15) = htonl(ipl);
WFIFOL(login_fd,19) = fd;   // identifica qual cliente está esperando a resposta
WFIFOSET(login_fd,23);
```

O login-server (`logchrif_parse_reqauth`, `src/login/loginchrif.cpp:69`) compara os quatro valores com o `auth_node` guardado e responde `0x2713` com `ok` ou `falhou`. Observe o comentário:

```cpp
// each auth entry can only be used once
login_remove_auth_node( account_id );
```

O ticket é **consumido** ao ser aceito, então não dá para reutilizá-lo (anti-replay). O campo `request_id` (o `fd` do cliente) volta na resposta para o char-server saber a qual cliente associar o resultado, já que as respostas são assíncronas.

Com a autenticação confirmada, o char-server lista os personagens da conta (consulta SQL) e o jogador escolhe um.

### 2.5 Passo 4: escolha do personagem e entrada no map-server

Este é o trecho mais rico, em `chclif_parse_charselect` (`src/char/char_clif.cpp:1074`). Em resumo:

1. Verifica se existe **algum map-server online com mapas** (`!map_server[i].maps.empty()`). Sem map-server, o cliente fica no char select aguardando.
2. Confirma por SQL que o personagem pertence à conta e **não está marcado para deleção** (impede pacote forjado).
3. Marca o personagem como online **antes** de carregar os dados (`char_set_char_online(-2, ...)`), para que ferramentas de terceiros saibam que os dados no SQL já não são confiáveis.
4. Carrega o personagem inteiro do SQL (`char_mmo_char_fromsql`).
5. Descobre **qual map-server hospeda o mapa** onde o personagem estava (`char_search_mapserver(cd->last_point.map, ...)`). Se nenhum hospeda, o cliente escolhe um mapa acessível.
6. Manda ao cliente o IP/porta do map-server (`chclif_send_map_data`).
7. Cria um `auth_node` **no próprio char-server** para essa conta (mesmo padrão de ticket temporário do login):

```cpp
// src/char/char_clif.cpp:1190
std::shared_ptr<struct auth_node> node = std::make_shared<struct auth_node>();
node->account_id = sd.account_id;
node->char_id = cd->char_id;
node->login_id1 = sd.login_id1;
node->login_id2 = sd.login_id2;
node->sex = sd.sex;
node->expiration_time = sd.expiration_time;
node->group_id = sd.group_id;
node->ip = session[fd]->client_addr;
char_get_authdb()[node->account_id] = node;
```

Agora o cliente conecta no map-server. O fluxo se repete: o map-server **não confia no cliente** e valida com o char-server.

- `clif_parse_WantToConnection` (`src/map/clif.cpp:~10700`) cria o `map_session_data` e chama `chrif_authreq`.
- `chrif_authreq` (`src/map/chrif.cpp:627`) manda `0x2b26` ao char-server: `account_id`, `char_id`, `login_id1`, sexo, IP do cliente.
- O char-server (`chmapif_parse_reqauth`, `src/char/char_mapif.cpp`) compara com o `auth_node`. Se bater, responde `0x2afd` com **o personagem inteiro serializado** (`memcpy(... cd.get(), sizeof(struct mmo_charstatus))`) mais `login_id2`, grupo e expiração. Se não bater, responde `0x2b27` (`authfail`).
- O map-server recebe em `chrif_authok` (`src/map/chrif.cpp:650`) → `pc_authok` (`src/map/pc.cpp:2080`), que monta o jogador na memória e o coloca no mapa.

O mesmo mecanismo serve para **trocar de map-server** durante o jogo (cruzar para um mapa hospedado por outro processo): `pc_setpos` → `chrif_changemapserver` (`0x2b05`) → char-server relê o personagem, escolhe o novo servidor e responde `0x2b06` com o novo IP/porta; o cliente reconecta lá, e o `auth_node` é consumido de novo.

**Linha do tempo completa:**

```
Cliente        Login-server          Char-server              Map-server
  │ CA_LOGIN ───────►│                      │                        │
  │                  │ valida, gera id1/id2 │                        │
  │◄─ lista chars ───│ (auth_node)          │                        │
  │                                         │                        │
  │ 0x65 (acc,id1,id2) ────────────────────►│                        │
  │                  │◄──── 0x2712 ─────────│                        │
  │                  │ ──── 0x2713 OK ─────►│ (consome auth_node)    │
  │◄─ lista de personagens ─────────────────│                        │
  │ CH_SELECT_CHAR ────────────────────────►│ carrega do SQL         │
  │◄─ IP/porta do map-server ───────────────│ (auth_node local)      │
  │                                                                  │
  │ 0x436 WantToConnection ─────────────────────────────────────────►│
  │                                         │◄──── 0x2b26 ───────────│
  │                                         │ ──── 0x2afd + char ───►│
  │◄─────────────────────── mundo ──────────────────────────────────│
```

### 2.6 Passo 5: o map-server se registra no char-server

O map-server, ao subir, conecta no char-server (`chrif_connect`, `src/map/chrif.cpp:352`) com `0x2af8`: usuário, senha, IP e porta que os **clientes** devem usar para chegar nele. O char-server (`chclif_parse_maplogin`, `src/char/char_clif.cpp:786`) compara com `charserv_config.userid/passwd` (as mesmas credenciais `s1`/`p1`, não é uma conta separada), procura um slot livre em `map_server[]` e responde `0x2af9`:

```cpp
// src/char/char_clif.cpp:803
chmapif_connectack(fd, 0); //success
map_server[i].fd = fd;
map_server[i].ip = ntohl(RFIFOL(fd,54));
map_server[i].port = ntohs(RFIFOW(fd,58));
...
session[fd]->func_parse = chmapif_parse;
```

Em seguida o map-server executa `chrif_connectack` (`src/map/chrif.cpp:482`), que **envia a lista de mapas que hospeda** (`chrif_sendmap`, pacote `0x2afa`, só mapas normais, não instâncias). O char-server guarda essa lista por servidor (é assim que `char_search_mapserver` sabe qual map-server tem qual mapa) e **retransmite** a lista para os *outros* map-servers (`0x2b04`, tratado em `chrif_recvmap`). Cada map-server fica sabendo "o mapa X está no servidor IP:porta" para poder mandar jogadores até lá.

Também no `chrif_connectack` dispara os eventos de script `OnInterIfInit`/`OnInterIfInitOnce`, ponto em que NPCs podem carregar dados globais.

### 2.7 Tráfego contínuo entre char e map

Depois de conectados, os pacotes mais comuns:

| Direção | Opcode | O que faz |
|---|---|---|
| map→char | `0x2b01` | **Salvar personagem**: manda o `mmo_charstatus` inteiro (`chrif_save`, `src/map/chrif.cpp:319`), com flag dizendo se o jogador está saindo |
| map→char | `0x2b17` / `0x2b19` | personagem offline / online |
| map→char | `0x2afc` / `0x2b1c` | pedir / salvar status (buffs) do personagem |
| map→char | `0x2b23` | keepalive (o char responde `0x2b24`) |
| char→map | `0x2b00` | número de usuários, usado como heartbeat |
| char→map | `0x2b1f` | desconectar um jogador (kick vindo do login/GM) |

A lista comentada completa de opcodes `0x2af8–0x2b2f` está no próprio `src/map/chrif.cpp:43`. É uma boa documentação de protocolo já pronta.

### 2.8 Serviços "inter-server" (guilda, party, correio...)

Funcionalidades que envolvem **jogadores em map-servers diferentes** (chat privado, guilda, party, correio, leilão...) não podem viver no map-server. Elas ficam no char-server, em `src/char/int_*.cpp`, e o map-server as acessa por pacotes da faixa `0x3000–0x38ff`:

- map→char: `0x3000–0x30ff` (`intif_*` em `src/map/intif.cpp`), despachados em `inter_parse_frommap` (`src/char/inter.cpp:1408`) por um `switch` que cai em um despachante por módulo:

```cpp
// src/char/inter.cpp:1433
default:
    if(  inter_party_parse_frommap(fd)
      || inter_guild_parse_frommap(fd)
      || inter_storage_parse_frommap(fd)
      || inter_pet_parse_frommap(fd)
      ...
```

- char→map: faixa `0x3800+`, com uma tabela de comprimentos `packet_len_table[]` (`src/map/intif.cpp:~43`), onde `-1` significa "tamanho variável, leia o `uint16` após o opcode".

Exemplo: um sussurro (`/w`) entre jogadores em map-servers diferentes é `intif_wis_message` (`0x3001`) → char-server → entregue como `0x3801` (`intif_parse_WisMessage`) no map-server do destinatário.

### 2.9 Resumo dos padrões de arquitetura (login/char/map)

1. **Separação por volatilidade de dados**: conta (login), personagem persistente (char), estado de mundo (map).
2. **Autenticação por ticket de uso único**, validado servidor-a-servidor, nunca confiando no cliente.
3. **Conexões servidor↔servidor permanentes com reconexão automática** (timers de 10 s) em vez de pedido-resposta HTTP.
4. **Servidores de jogo se registram sozinhos**, declarando quais mapas hospedam; o char-server age como *service registry*.
5. **O personagem inteiro trafega em uma struct binária** (`mmo_charstatus`) entre char e map. Simples e rápido, mas amarra os dois lados à mesma versão do binário.
6. **Parsers por máquina de estados com `RFIFOREST`**: cada handler checa se o pacote chegou inteiro e, senão, retorna 0 para esperar mais bytes.

---

## 3. O sistema de batalha (`battle.cpp`)

`src/map/battle.cpp` tem ~9 200 linhas. A ideia central: **todo ataque, de qualquer origem, passa por uma função de cálculo pura que devolve uma struct `Damage`, e só depois o dano é aplicado**. Essa separação "calcular → aplicar" é o que você mais deve copiar.

### 3.1 A struct `Damage` e os tipos de ataque

Em `src/map/battle.hpp:90`:

```cpp
struct Damage {
#ifdef RENEWAL
    int64 statusAtk, statusAtk2, weaponAtk, weaponAtk2, equipAtk, equipAtk2,
          masteryAtk, masteryAtk2, percentAtk, percentAtk2;
#else
    int64 basedamage;
#endif
    int64 damage, damage2;        // mão direita / mão esquerda
    enum e_damage_type type;      // normal, crítico, multi-hit...
    int16 div_;                   // número de golpes
    int32 amotion, dmotion;       // tempo de ataque / de recuo
    int32 blewcount;              // knockback
    int32 flag;                   // BF_WEAPON, BF_MAGIC, BF_MISC, BF_SHORT, BF_LONG...
    int32 miscflag;
    enum damage_lv dmg_lv;        // resultado: ATK_NONE/LUCKY/FLEE/MISS/BLOCK/DEF
    bool isspdamage;              // dano em SP (números azuis)
};
```

O **resultado** do ataque é `damage_lv` (`battle.hpp:24`):

| Valor | Significado |
|---|---|
| `ATK_NONE` | não foi um ataque (ex.: sem munição) |
| `ATK_LUCKY` | esquivou com sorte (*lucky dodge*) |
| `ATK_FLEE` | esquivou |
| `ATK_MISS` | errou (por modificador de elemento/raça) |
| `ATK_BLOCK` | bloqueado por habilidade |
| `ATK_DEF` | acertou |

Há **três famílias de dano**, escolhidas por `battle_calc_attack` (`src/map/battle.cpp:6753`):

```cpp
switch(attack_type) {
    case BF_WEAPON: d = battle_calc_weapon_attack(bl,target,skill_id,skill_lv,flag); break;
    case BF_MAGIC:  d = battle_calc_magic_attack(bl,target,skill_id,skill_lv,flag);  break;
    case BF_MISC:   d = battle_calc_misc_attack(bl,target,skill_id,skill_lv,flag);   break;
```

Físico (arma), mágico (MATK) e "misc" (armadilhas, habilidades de tipo fixo). O mesmo ponto de entrada serve a **ataque básico** (`skill_id = 0`) e a **habilidades**: um ataque básico é apenas "a habilidade 0".

Logo após o cálculo, `battle_calc_attack` normaliza o resultado: se `damage + damage2 < 1`, marca `ATK_MISS` e zera `dmotion`; e sempre dá uma chance de *Weapon Blocking* disparar mesmo no miss.

### 3.2 O ciclo de um ataque básico

O ponto de entrada para ataque automático é `battle_weapon_attack` (`battle.cpp:7133`). O fluxo:

1. **Validações**: origem e alvo estão no mapa (`prev != nullptr`)? Se o jogador usa arco/arma de fogo, há munição certa equipada? Senão devolve `ATK_NONE` e avisa o cliente (`clif_arrow_fail`).
2. **Reações do alvo e "pré-ataque" do atacante**, que **substituem** o ataque normal e retornam cedo: *Auto Counter* do alvo (`ATK_BLOCK`), *Blade Stop*, *Triple Attack* do atacante (rola chance e executa como habilidade), *Sacrifice* etc. Cada um chama `skill_attack(...)` com outro `skill_id` e dá `return`.
3. **Cálculo**: `wd = battle_calc_attack(BF_WEAPON, src, target, 0, 0, flag)` (`battle.cpp:7340`).
4. **Modificações pós-cálculo** que dependem de status ativos (Spell Fist, Giant Growth, Vigor...), aplicadas em `wd.damage`.
5. **Consumo de munição** (`battle_consume_ammo`).
6. **Efeitos de acerto** (ex.: *Duple Light* dispara habilidades extras).
7. **Envio ao cliente**: `clif_damage(...)` com os números e tempos de animação.
8. **Aplicação do dano**, possivelmente atrasada: `battle_delay_damage` (`battle.cpp:414`) agenda a perda real de HP para o instante em que a animação do golpe "bate" (`amotion`), e trata redirecionamentos como *Devotion*. Daí chama `battle_damage` (`battle.cpp:319`).
9. **Pós-acerto**: roubo de vida/SP (`battle_drain`), *autocast* de habilidades por equipamento (cartas, buffs), contra-ataques...

Em `battle_damage` (`battle.cpp:319`) a regra fundamental fica clara:

```cpp
t_tick delay = battle_calc_walkdelay(*target, damage, div_, tick);
...
if (sd && battle_check_coma(*sd, *target, (e_battle_flag)attack_type))
    dmg_change = status_damage(src, target, damage, 0, delay, 16, skill_id); // Coma
else if (dmg_lv > ATK_BLOCK)
    dmg_change = status_fix_damage(src, target, damage, delay, skill_id);
if (attack_type && !status_isdead(*target) && additional_effects)
    skill_additional_effect(src, target, skill_id, skill_lv, attack_type, dmg_lv, tick);
```

Só `ATK_DEF` (maior que `ATK_BLOCK`) causa perda de HP; e os **efeitos adicionais** (status, stun...) só rodam se o alvo ainda estiver vivo. Mudar HP é responsabilidade de `status.cpp` (`status_fix_damage`), não de `battle.cpp`.

### 3.3 O pipeline de dano físico (`battle_calc_weapon_attack`)

`battle_calc_weapon_attack` (`battle.cpp:5387`) é uma **linha de montagem**. Em vez de uma fórmula gigante, cada etapa é uma função `static` pequena que lê e modifica `wd`:

```cpp
wd = initialize_weapon_data(src, target, skill_id, skill_lv, wflag);
right_element = battle_get_weapon_element(...EQI_HAND_R...);
left_element  = battle_get_weapon_element(...EQI_HAND_L...);
...
if(!is_attack_hitting(&wd, src, target, skill_id, skill_lv, true))
    wd.dmg_lv = ATK_FLEE;
else if(!(infdef = is_infinite_defense(target, wd.flag))) {   // plantas: sem matemática
    battle_calc_skill_base_damage(&wd, src, target, 0, 0);    // dano base de ataque normal
    ...
    ATK_RATE(wd.damage, wd.damage2, battle_calc_attack_skill_ratio(...)); // multiplicador da habilidade
    ATK_ADD (wd.damage, wd.damage2, battle_calc_skill_constant_addition(...)); // bônus fixo
    ...
    battle_calc_defense_reduction(&wd, ...);
    battle_calc_attack_post_defense(&wd, ...);
}
battle_calc_element_damage(&wd, src, target, skill_id, skill_lv);
if (is_attack_critical(&wd, src, target, skill_id, skill_lv, false)) { ... }
...
battle_calc_attack_left_right_hands(&wd, ...);
battle_calc_attack_gvg_bg(&wd, ...);
battle_calc_weapon_final_atk_modifiers(&wd, ...);
battle_absorb_damage(target, &wd);
battle_do_reflect(BF_WEAPON, &wd, src, target, skill_id, skill_lv);
return wd;
```

Ordem conceitual das etapas:

| # | Etapa | Função | O que decide |
|---|---|---|---|
| 1 | **Acerto ou esquiva?** | `is_attack_hitting` (`:3228`) | compara HIT do atacante contra FLEE do alvo |
| 2 | **Crítico?** | `is_attack_critical` (`:3017`) | chance de crítico vs. LUK do alvo |
| 3 | **Dano base** | `battle_calc_skill_base_damage` (`:3963`) | ATK de status + arma + equipamento, com variância |
| 4 | **Multiplicador da skill** | `battle_calc_attack_skill_ratio` (`:4407`) | "esta habilidade causa 300% de ATK" |
| 5 | **Constante aditiva** | `battle_calc_skill_constant_addition` (`:4483`) | dano fixo somado depois do multiplicador |
| 6 | **Defesa** | `battle_calc_defense_reduction` (`:4720`) | subtrai DEF (hard) e VIT-DEF (soft) |
| 7 | **Elemento** | `battle_calc_element_damage` (`:3645`) → `battle_attr_fix` (`:511`) | tabela elemento × elemento |
| 8 | **Cartas/Bônus** | `battle_calc_cardfix` (`:769`) | % extra por raça/elemento/tamanho |
| 9 | **PvP / GvG / BG** | `battle_calc_attack_gvg_bg`, `battle_calc_*_damage` | redutores por tipo de mapa |
| 10 | **Modificadores finais** | `battle_calc_weapon_final_atk_modifiers` (`:5166`) | barreiras, imunidades, buffs defensivos |
| 11 | **Absorção/reflexão** | `battle_absorb_damage`, `battle_do_reflect` (`:5334`) | cura por absorção, dano refletido |

Nota importante: o arquivo é compilado de dois jeitos. `#ifdef RENEWAL` alterna **fórmulas pré-renewal e renewal** (ex.: em pré-renewal `hitrate` começa em 80; em renewal começa em 0). Isso é controlado por uma flag de compilação e pelas pastas `db/re/` vs `db/pre-re/`.

#### Acerto (HIT vs FLEE)

Direto de `is_attack_hitting` (`battle.cpp:3228`), trecho pré-renewal:

```cpp
flee = tstatus->flee;
#ifdef RENEWAL
    hitrate = 0;   //Default hitrate
#else
    hitrate = 80;  //Default hitrate
#endif
...
hitrate += sstatus->hit - flee;
...
hitrate = cap_value(hitrate, battle_config.min_hitrate, battle_config.max_hitrate);
...
return (rnd()%100 < hitrate);
```

Antes disso há "atalhos" que **forçam acerto**: crítico, `perfect_hit`, alvo com status debilitante (`tsc->opt1`: congelado, atordoado, etc.), skills com a flag `NK_IGNOREFLEE`. Depois, o jogo ainda aplica uma **penalidade por multidão**: se muitos inimigos estão mirando o mesmo alvo (`unit_counttargeted`), o FLEE dele cai (`agi_penalty_type`, `agi_penalty_count`, `agi_penalty_num`). É uma mecânica anti-"tank infinito".

#### Crítico

`is_attack_critical` (`battle.cpp:3017`) começa de `sstatus->cri`, soma bônus (raça do alvo, bônus de arco) e **subtrai `LUK` do alvo** (`cri -= tstatus->luk * 2`; contra jogador atacado por monstro, o multiplicador é 3). Alvo dormindo dobra a chance. Skills só podem critar se tiverem a flag `NK_CRITICAL` no `skill_db`.

#### Defesa

`battle_calc_defense_reduction` (`battle.cpp:4720`) separa dois tipos de defesa:

- `def1`: DEF "de equipamento" (hard).
- `def2`: DEF "de status/VIT" (soft). Em pré-renewal, para jogadores: `vit_def = 3*def2/10 + rnd(0, def2²/150 - 3*def2/10 - 1) + def2/2`, ou seja, **tem um componente aleatório**.

E há ainda `vit_penalty_type` (parecido com a penalidade de FLEE): muitos atacantes no mesmo alvo reduzem sua DEF.

#### Elemento

`battle_attr_fix` (`battle.cpp:511`) consulta a tabela `db/attr_fix.yml` por `(nível do elemento defensor, elemento atacante, elemento defensor)` e devolve um **percentual** (ex.: 150 = +50%, 0 = imune):

```cpp
ratio = elemental_attribute_db.getAttribute(def_lv, atk_elem, def_type);
```

Buffs de elemento (Volcano, Violent Gale, Deluge) ajustam esse `ratio` antes da multiplicação final. Para quem cria um jogo: **uma tabela de dados de N×N elementos resolve toda a "pedra-papel-tesoura" elemental**, sem `if` no código.

### 3.4 Quem pode atacar quem: `battle_check_target`

`battle_check_target(src, target, flag)` (`battle.cpp:7869`) devolve se o alvo é inimigo, aliado, etc., considerando: mestre/escravo (`battle_get_master`), tipos (jogador/monstro/pet/homúnculo...), permissões (`PC_PERM_DISABLE_PVM`), mapflags (pvp, gvg, bg), party, guild. É consultado por skills de área, por IA de monstro e por auto-ataque. Uma única função que responde "é válido atacar?" evita que cada habilidade reimplemente regras de PvP.

### 3.5 Configuração em vez de código: `conf/battle/*.conf`

Muitos números não são constantes no código; são lidos de `conf/battle/*.conf` para a struct global `battle_config`. Exemplos reais:

- `conf/battle/battle.conf:79`: `max_hitrate: 100` (teto de HIT)
- `conf/battle/battle.conf:101`: `vit_penalty_type: 1`
- `conf/battle/battle.conf:117`: `weapon_defense_type: 0`
- `conf/battle/monster.conf:272`: `ksprotection: 0` (anti kill-steal)

`battle_adjust_conf` (`battle.cpp:8963`) converte alguns desses valores amigáveis ("ASPD máximo: 193") nos valores internos (delay em ms) uma vez no boot, e `battle_set_defaults` (`:8953`) aplica os defaults. **Balanceamento mexe em `.conf`, não em C++.**

### 3.6 O que levar para o seu jogo (combate)

- **Função de cálculo sem efeitos colaterais** que devolve uma struct. Facilita testes unitários e "prever dano" (tooltip, simulador).
- **Pipeline de etapas nomeadas**, não uma fórmula única. Cada regra de design vira um passo substituível.
- **Resultado em enum de níveis** (esquivou / bloqueou / acertou) separado do número do dano.
- **Aplicar dano separado de animar dano**, com atraso sincronizado ao `amotion`.
- **Dados em tabelas** (elementos, tamanhos de arma, defesa de monstros) e **balanceamento em arquivos de config**.
- **Cuidado**: o rAthena acumulou 20 anos de exceções por habilidade (há `if (skill_id == ...)` por todo lado). Para um jogo novo, prefira mover regras específicas para dados ou para classes por habilidade. O próprio projeto já começou isso: `skill->impl->modifyDamageData(...)`/`modifyHitRate(...)` em `battle.cpp:5415` e `:3281`.

---

## 4. Criando NPCs, itens e monstros

O conteúdo do jogo é **dado + script**, não C++:

| O que | Onde | Formato |
|---|---|---|
| Itens | `db/re/item_db_*.yml` (Renewal) / `db/pre-re/` | YAML |
| Monstros | `db/re/mob_db.yml` / `db/pre-re/mob_db.yml` | YAML |
| Habilidades de monstros | `db/re/mob_skill_db.txt` | texto CSV |
| NPCs, warps, spawns, shops | `npc/**/*.txt` | linguagem de script do rAthena |
| Lista de scripts carregados | `npc/scripts_*.conf` | uma linha `npc: caminho` por script |
| Referência de comandos | `doc/script_commands.txt` | texto |

### 4.0 A regra de ouro: não edite os arquivos oficiais, use `import`

O `db/readme.md` explica: coloque **só as suas entradas** em `db/import/` e o servidor as aplica por cima, para você atualizar o rAthena sem conflitos de merge.

O mecanismo está no rodapé de cada DB. Por exemplo, `db/item_db.yml:93-97`:

```yaml
  - Path: db/pre-re/item_db.yml
    Mode: Prerenewal
  - Path: db/re/item_db.yml
    Mode: Renewal
  - Path: db/import/item_db.yml
```

e `db/mob_db.yml` termina igual, com `Path: db/import/mob_db.yml`. O carregador (`YamlDatabase::parseImports`, `src/common/database.cpp:176`) lê o arquivo base e **depois** processa cada `Path`. Entradas com o mesmo `Id` **sobrescrevem** as anteriores.

Os modelos já vêm prontos em `db/import-tmpl/` (copie `item_db.yml` e `mob_db.yml` para `db/import/`, que ainda não existe no repositório). Esses modelos têm **toda a documentação de campos no cabeçalho** (leia `db/import-tmpl/item_db.yml` e `db/import-tmpl/mob_db.yml`).

Para scripts de NPC, o equivalente é `npc/custom/` + `npc/scripts_custom.conf`. As linhas já vêm comentadas:

```
//npc: npc/custom/healer.txt
```

Remover as `//` ativa o script. Para os seus, adicione uma linha `npc: npc/custom/meu_npc.txt`.

### 4.1 Itens

#### Exemplo real 1: item de uso (poção)

`db/re/item_db_usable.yml:99`:

```yaml
  - Id: 501
    AegisName: Red_Potion
    Name: Red Potion
    Type: Healing
    Buy: 10
    Weight: 70
    Script: |
      itemheal rand(45,65),0;
```

- `Id`: número único. `AegisName`: identificador usado nos scripts e nos outros YAML (sem espaços).
- `Buy`: preço de compra no NPC. Se `Sell` for omitido, vale metade. `Weight`: cada 10 = 1 de peso.
- `Script`: **o efeito do item é um pedacinho de script**. `itemheal HP,SP` cura; `rand(45,65)` sorteia entre 45 e 65.

#### Exemplo real 2: arma

`db/re/item_db_equip.yml:2582`:

```yaml
  - Id: 1201
    AegisName: Knife
    Name: Knife
    Type: Weapon
    SubType: Dagger
    Buy: 50
    Weight: 400
    Attack: 17
    Range: 1
    Slots: 3
    Jobs:
      Alchemist: true
      Archer: true
      Assassin: true
      ...
```

`Slots: 3` são os encaixes de carta. `Jobs` lista as classes que podem equipar.

#### Exemplo real 3: carta (bônus permanente ao equipar)

`db/re/item_db_etc.yml:2668`:

```yaml
  - Id: 4001
    AegisName: Poring_Card
    Name: Poring Card
    Type: Card
    Buy: 20
    Weight: 10
    Locations:
      Armor: true
    Flags:
      BuyingStore: true
      DropEffect: CLIENT
    Script: |
      bonus bLuk,2;
      bonus bFlee2,1;
```

O `Script` de equipamento usa `bonus` (e variantes `bonus2`, `bonus3`...) que alteram os status do jogador **enquanto o item estiver equipado**. Outros exemplos reais do mesmo arquivo: `bonus2 bAddRace,RC_DemiHuman,5;` (+5% de dano contra semi-humanos). A lista completa de `bonus` está em `doc/item_bonus.txt`.

#### Seu primeiro item customizado (exemplo **didático**)

Em `db/import/item_db.yml` (crie o arquivo a partir de `db/import-tmpl/item_db.yml`):

```yaml
Header:
  Type: ITEM_DB
  Version: 3

Body:
  - Id: 99001                 # didático: confira antes que o Id está livre (grep -rn "Id: 99001" db/)
    AegisName: Tonico_Do_Estudante
    Name: Tonico do Estudante
    Type: Healing
    Buy: 200
    Weight: 50
    Script: |
      itemheal rand(100,150), 20;
      sc_start SC_BLESSING, 60000, 5;
```

`sc_start SC_BLESSING,60000,5` aplica o status *Blessing* nível 5 por 60 000 ms (a mesma forma usada no `healer.txt`, ver 4.3).

O campo de documentação (`# - Id`, `AegisName`, `Type`, `SubType`, `Flags`, `Trade`, `Script`, `EquipScript`, `UnEquipScript`...) está no cabeçalho de `db/import-tmpl/item_db.yml`.

> Para o **cliente oficial do RO**, o item também precisa existir nos arquivos do cliente (nome, ícone, sprite). Num jogo próprio (Unity) isso não se aplica: o dado do servidor é a fonte e o cliente só o consome por ID.

### 4.2 Monstros

#### Exemplo real: Poring

`db/re/mob_db.yml:136`:

```yaml
  - Id: 1002
    AegisName: PORING
    Name: Poring
    Level: 1
    Hp: 55
    BaseExp: 150
    JobExp: 40
    Attack: 1
    Attack2: 1
    Defense: 2
    MagicDefense: 5
    Str: 6
    Int: 0
    Dex: 6
    Luk: 5
    AttackRange: 1
    SkillRange: 10
    ChaseRange: 12
    Size: Medium
    Race: Plant
    Element: Water
    ElementLevel: 1
    WalkSpeed: 400
    AttackDelay: 1872
    AttackMotion: 672
    ClientAttackMotion: 288
    DamageMotion: 480
    Ai: 02
    Drops:
      - Item: Jellopy
        Index: 0
        Rate: 7000
      - Item: Knife_
        Index: 1
        Rate: 100
      - Item: Sticky_Mucus
        Index: 2
        Rate: 400
      - Item: Apple
        Index: 3
        Rate: 1000
```

Leitura dos campos mais relevantes:

- **Combate** (alimentam o `battle.cpp` do capítulo 3): `Attack`/`Attack2` (faixa de dano), `Defense`/`MagicDefense`, `Str/Int/Dex/Luk` (alimentam HIT, FLEE, crítico...), `Size`, `Race`, `Element` + `ElementLevel` (consulta em `attr_fix.yml`: um Poring é *Água nível 1*, logo toma mais dano de Vento).
- **Comportamento**: `AttackRange`, `SkillRange`, `ChaseRange` (em células), `WalkSpeed` (menor = mais rápido), `Ai` (tipo de IA; o modelo documenta os modos extras em `Modes:`).
- **Tempos**: `AttackDelay` (intervalo entre ataques), `AttackMotion` (animação do golpe), `DamageMotion` (recuo ao apanhar). São os `amotion`/`dmotion` da `struct Damage`.
- **Recompensas**: `BaseExp`, `JobExp`, `Drops` com `Rate` em **escala de 10 000** (`Jellopy` 7000 = 70%; `Knife_` 100 = 1%). `MvpDrops` e `MvpExp` existem para chefes (veja o modelo comentado em `db/import-tmpl/mob_db.yml`, com um exemplo de MVP, Baphomet).

#### Seu primeiro monstro customizado (exemplo **didático**)

Em `db/import/mob_db.yml`:

```yaml
Header:
  Type: MOB_DB
  Version: 3

Body:
  - Id: 30000                  # didático: faixas válidas de mob: 1000-3999 e 20020-31999 (src/map/mob.cpp:61-64)
    AegisName: PORING_ESTUDANTE
    Name: Poring Estudante
    Level: 10
    Hp: 400
    BaseExp: 300
    JobExp: 150
    Attack: 20
    Attack2: 30
    Defense: 5
    MagicDefense: 5
    Str: 10
    Dex: 15
    Luk: 5
    AttackRange: 1
    SkillRange: 10
    ChaseRange: 12
    Size: Small
    Race: Plant
    Element: Water
    ElementLevel: 1
    WalkSpeed: 300
    AttackDelay: 1500
    AttackMotion: 600
    DamageMotion: 400
    Ai: 02
    Drops:
      - Item: Jellopy
        Rate: 5000
      - Item: Tonico_Do_Estudante   # o item criado em 4.1
        Rate: 1000
```

Para ele aparecer no mundo, basta uma linha de spawn (ver 4.3).

### 4.3 NPCs (scripts)

#### Anatomia de uma linha de NPC

Cada NPC é **uma linha de cabeçalho + um bloco de código**. Formato geral (de `doc/script_commands.txt`):

```
<mapa>,<x>,<y>,<direção>	script	<Nome>	<sprite>,{
    ...código...
}
```

Os campos são separados por **TAB**, não espaços. `<direção>` é um número de 0 a 7. `<sprite>` é o ID de visual do NPC no cliente.

#### Exemplo real 1: curandeiro (`npc/custom/healer.txt`)

```
-	script	Healer	-1,{

	.@Price = 0;	// Zeny required for heal
	.@Buffs = 0;	// Also buff players? (1: yes / 0: no)
	.@Delay = 0;	// Heal delay, in seconds

	if (@HD > gettimetick(2))
		end;
	if (.@Price) {
		message strcharinfo(0), "Healing costs " + callfunc("F_InsertComma",.@Price) + " Zeny.";
		if (Zeny < .@Price)
			end;
		if (select("^0055FFHeal^000000:^777777Cancel^000000") == 2)
			end;
		Zeny -= .@Price;
	}
	specialeffect2 EF_HEAL2;
	percentheal 100,100;
	if (.@Buffs) {
		specialeffect2 EF_INCAGILITY;
		sc_start SC_INCREASEAGI,240000,10;
		specialeffect2 EF_BLESSING;
		sc_start SC_BLESSING,240000,10;
	}
	if (.@Delay)
		@HD = gettimetick(2) + .@Delay;
	end;
}
```

Conceitos que aparecem:

- **Prefixos de variável**: `.@x` = local ao script (some ao terminar); `@x` = temporária do jogador (some ao deslogar); `x` sem prefixo = **permanente do personagem** (salva no char-server); `$x` = global do servidor; `.x` = do NPC; `$@x` = global temporária. É o sistema de persistência de estado de quest, veja `BEARD_QUEST` mais abaixo.
- `Zeny`, `strcharinfo(0)`: lêem dados do jogador que está falando com o NPC.
- `select("a:b")`: menu; devolve o índice escolhido (1, 2...).
- `percentheal 100,100`: cura 100% de HP e SP. `sc_start`: aplica status por N milissegundos.
- `end;` termina o script (`close;` fecha a janela de diálogo).

O NPC é então **instanciado** (uma vez por cidade) por `duplicate`, no fim do mesmo arquivo:

```
prontera,162,193,4	duplicate(Healer)	Healer#prt	909
geffen,115,72,6	duplicate(Healer)	Healer#gef	909
```

`909` é o sprite. O truque de **definir uma vez e duplicar** evita copiar lógica.

Para ligá-lo ao servidor: tire as `//` da linha `//npc: npc/custom/healer.txt` em `npc/scripts_custom.conf`.

#### Exemplo real 2: diálogo com missão (`npc/custom/quests/bandit_beard.txt`)

```
umbala,126,129,4	script	Bearded Man#bandit	120,{
	if(BEARD_QUEST == 4 ) goto L_MAKE;
	if(BEARD_QUEST >= 5 ) goto L_DONE;
	if(BEARD_QUEST >= 1 ) goto L_THREAD;

	mes "[Bearded Man]";
	mes "Beards! Get your wonderful beards!";
	mes "Would you like a beard?";
	next;
	menu "Yes, I'd like some facial hair!",-,"No thanks, thats gross!",M_NO;
	...
	set BEARD_QUEST,1;
```

- `mes "..."` escreve uma linha na janela de diálogo; `next;` espera o jogador clicar "Próximo".
- `menu "texto",ROTULO,...` mostra opções e desvia para o rótulo da escolhida.
- `BEARD_QUEST` é uma **variável permanente do personagem**: o NPC é uma **máquina de estados**, o número diz em que passo da missão o jogador está.

Este arquivo usa o estilo antigo (`goto`, `set`, `menu`). Para scripts novos, prefira o estilo de `healer.txt` (`if/else`, `select`, `switch`, atribuições com `=`).

#### Exemplo real 3: NPC sem corpo + agendamento (`npc/custom/etc/floating_rates.txt`)

```
-	script	FloatingRates	-1,{
OnInit:
//add any other HOURS
OnHour00:
OnHour06:
OnHour12:
OnHour18:
//-------------------
	set $@brate,rand(100,150);
	set $@jrate,rand(100,150);
```

O mapa `-` e sprite `-1` indicam um NPC **invisível**: ele existe só para reagir a eventos. Os rótulos `OnInit:` (ao iniciar o servidor) e `OnHourNN:` (a cada hora cheia) são **gatilhos**. Ele sorteia multiplicadores de EXP globais (`$@brate`, `$@jrate`).

Outros gatilhos reais no repositório: `OnNPCKillEvent:` (alguém matou um monstro; ver `npc/custom/quests/questboard.txt:259`, que usa `killedrid` para identificar qual monstro caiu e contar progresso de caça), `OnTouch`, `OnTimer<ms>`, `OnPCLoginEvent`.

#### Exemplo real 4: comércio (`npc/merchants/shops.txt:49`)

```
alb2trea,87,65,5	shop	Tool Dealer#alb	83,1750:-1,1751:-1,1752:-1,501:-1,502:-1,503:-1,504:-1,506:-1,645:-1,656:-1
```

Loja sem script: cada par `ID:preço` define um item à venda; `-1` significa "usar o preço de compra do `item_db`". `501` é a Red Potion de 4.1. Também existe `cashshop` (`npc/merchants/cash_trader.txt:27`), com o mesmo formato.

#### Exemplo real 5: warp (portal) (`npc/warps/cities/prontera.txt:20`)

```
prontera,107,215,0	warp	prt01	2,2,prt_in,240,139
```

Em `prontera` (107,215), uma área de 2×2 células leva para `prt_in` (240,139).

#### Exemplo real 6: spawn de monstros (`npc/re/mobs/fields/prontera.txt:94`)

```
prt_fild08,0,0	monster	Poring	1002,20,5000
prt_fild08,0,0	monster	Lunatic	1063,20,5000
prt_fild08,0,0	monster	Fabre	1007,10,5000
```

Formato: `<mapa>,x,y  monster  <nome exibido>  <ID do mob_db>,<quantidade>,<respawn em ms>`. Coordenadas `0,0` = posição aleatória. `1002` é o ID do Poring em 4.2. Segundo a documentação: *"Delay1 and delay2 control monster respawn delays - the first one is the fixed base respawn time, and the second is random variance"*.

Para criar o **seu** monstro: `prt_fild08,0,0	monster	Poring Estudante	30000,5,10000`.

Também há o comando `monster` (dentro de scripts, para eventos/invocações): `monster "<mapa>",<x>,<y>,"<nome>",<id>,<quantidade>{,"<rótulo de evento>"}`; monstros assim **não renascem**, e o rótulo opcional executa um trecho de script quando morrem.

#### Exemplo real 7: flags de mapa (`npc/mapflag/pvp.txt:13`)

```
pvp_y_1-1	mapflag	pvp
pvp_y_1-2	mapflag	pvp
```

Ativa regras especiais por mapa (aqui, PvP). A lista está em `doc/mapflags.txt`. É isso que `battle_check_target` (capítulo 3) consulta para decidir se jogadores podem se atacar.

#### NPC didático completo, juntando tudo (**inventado para este guia**)

```
// npc/custom/professor.txt
prontera,155,185,4	script	Professor Poring	909,{
	mes "[Professor Poring]";
	mes "Traga 5 Jellopy e eu te dou um Tonico do Estudante.";
	next;
	if (select("Entregar:Sair") == 2)
		close;
	if (countitem(Jellopy) < 5) {
		mes "[Professor Poring]";
		mes "Voce so tem " + countitem(Jellopy) + ".";
		close;
	}
	delitem Jellopy, 5;
	getitem Tonico_Do_Estudante, 1;
	mes "[Professor Poring]";
	mes "Bom estudo!";
	close;
}

prt_fild08,0,0	monster	Poring Estudante	30000,5,10000
```

Para ativar: adicione `npc: npc/custom/professor.txt` em `npc/scripts_custom.conf`. `countitem`, `delitem` e `getitem` são comandos documentados em `doc/script_commands.txt`. Confira os nomes antes de usar: `AegisName` precisa existir no `item_db`.

### 4.4 O mapa mental do conteúdo

```
      mob_db.yml  ────────►  ID do monstro  ◄──── spawn (npc/.../*.txt)
         │ Drops: Item                                │
         ▼                                            ▼
      item_db_*.yml  ◄──── getitem / shop / delitem ── script de NPC
         │ Script:                                    │
         ▼                                            ▼
   bonus / itemheal / sc_start  ──────────►  status.cpp  ──► battle.cpp
```

Itens, monstros e NPCs se ligam **por nome ou ID**, sem código C++ no meio. Para testar, suba os três servidores e use comandos de GM (ver `doc/atcommands.txt`).

---

## 5. Lições para o seu jogo

Resumo do que vale a pena transportar para o Little Warriors (Unity) ou outro projeto:

### Arquitetura de servidor
- **Separe por volatilidade e escala**: autenticação (raro, leve), dados persistentes (consistência) e simulação de mundo (CPU quente). O rAthena escala adicionando map-servers.
- **Ticket de uso único** entre servidores, validado por consulta, em vez de confiar no cliente.
- **Registro dinâmico de servidores de mundo** declarando o que hospedam (mapas), com reconexão automática.
- **Cliente nunca escreve no banco**; o servidor de mundo envia o estado, o servidor de dados persiste.
- Para um jogo moderno, você provavelmente trocaria os pacotes binários por Protobuf/MessagePack/gRPC e o `memcpy` de struct por serialização versionada, mas o *desenho* dos fluxos acima continua válido.

### Combate
- Cálculo puro → struct de resultado → aplicação separada.
- Pipeline de etapas; resultado como enum; atraso de dano sincronizado com animação.
- Tabela de elementos e outras relações em dados; constantes de balanceamento fora do código.
- Evite o caminho do "if por habilidade" espalhado: modele cada habilidade como dado + classe/estratégia.

### Conteúdo
- **Itens com script embutido** (`Script:` no YAML) dão grande flexibilidade com pouco código C++.
- **Camada de `import`** para customização sem conflito de merge com o upstream.
- **NPCs como máquina de estados** com variáveis persistentes por personagem.
- **Eventos nomeados** (`OnInit`, `OnNPCKillEvent`, `OnHour06`) como ponto de extensão.
- **Scripts "definir uma vez, instanciar várias"** (`duplicate`).

### Armadilhas a evitar
- Misturar dois modos de jogo na mesma base com `#ifdef` (RENEWAL vs pré-renewal) deixa o código difícil de ler.
- Protocolos escritos à mão (offsets numéricos) são frágeis. O rAthena está migrando para structs tipadas.
- Dados enviados como `memcpy` de struct amarram versões de servidores (todos os processos precisam ser da mesma versão).

---

## 6. Mapa de arquivos para continuar estudando

**Rede e servidores**
- `src/common/socket.cpp` — loop de rede, buffers `RFIFO*/WFIFO*`
- `src/login/login.cpp` — autenticação (`login_mmo_auth`)
- `src/login/loginclif.cpp` — protocolo login↔cliente (+ `logclif_parse_reqcharconnec`)
- `src/login/loginchrif.cpp` — protocolo login↔char (`logchrif_parse`)
- `src/char/char_logif.cpp` — char→login (conexão, timer de reconexão)
- `src/char/char_clif.cpp` — char↔cliente (`chclif_parse_reqtoconnect`, `chclif_parse_charselect`, `chclif_parse_maplogin`)
- `src/char/char_mapif.cpp` — char↔map (`chmapif_parse`, `chmapif_parse_reqauth`)
- `src/char/inter.cpp`, `src/char/int_*.cpp` — serviços inter-server (guilda, party, correio...)
- `src/map/chrif.cpp` — map→char (lista comentada de opcodes na linha 43)
- `src/map/intif.cpp` — map→inter-server

**Mundo e jogo**
- `src/map/battle.cpp`, `battle.hpp` — combate
- `src/map/status.cpp` — status, buffs, aplicação real de HP/SP
- `src/map/skill.cpp` — habilidades (`skill_attack` chama `battle_calc_attack`)
- `src/map/mob.cpp` — monstros e IA
- `src/map/script.cpp`, `npc.cpp` — interpretador de scripts, NPCs
- `src/map/pc.cpp` — jogador (`pc_authok`, `pc_setpos`)
- `src/map/clif.cpp` — tudo que o map-server manda/recebe do cliente

**Dados e conteúdo**
- `db/readme.md` — como usar `db/import/`
- `db/import-tmpl/` — modelos documentados
- `db/re/` e `db/pre-re/` — bancos Renewal e pré-Renewal
- `db/attr_fix.yml` — tabela de elementos
- `npc/` — scripts de NPC
- `conf/battle/*.conf` — balanceamento
- `doc/script_commands.txt`, `doc/item_bonus.txt`, `doc/mapflags.txt`, `doc/atcommands.txt` — referências

**Sugestão de roteiro de estudo**
1. Suba os 3 servidores localmente e acompanhe os logs de login (`Connection of the account ... accepted`, `request connect`, `Selected char`).
2. Leia `chrif.cpp:43-100` (lista de pacotes) e o fluxo 2.3 → 2.6 deste guia com o código aberto.
3. Coloque um `ShowDebug` em `battle_calc_weapon_attack` e bata em um Poring para ver o pipeline passo a passo.
4. Crie o item, o monstro e o NPC dos exemplos didáticos da seção 4.
