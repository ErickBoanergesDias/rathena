# Login server (porta 6900): todos os pacotes com o cliente

Fonte: handlers em `src/login/loginclif.cpp` (tabela de registro em `:483-498`, despacho em `logclif_parse` `:506-554`), structs em `src/common/packets.hpp`, regras de autenticação em `src/login/login.cpp:296-415`.
Tamanhos conferidos com `sizeof`/`offsetof` compilando os headers com `PACKETVER=20211103`.

**Total: 11 pacotes que o cliente pode enviar (CA/CT) e 5 que o servidor envia (AC/SC/TC).** Para o Unity, o mínimo é `0x0064` → `0x0AC4` / `0x083E` / `0x0081`, mais o keepalive `0x0200`.

## Resumo

| Dir | Opcode | Nome | Tam | Uso | Struct | Handler / emissor | Etapa |
|---|---|---|---|---|---|---|---|
| C→S | `0x0064` | CA_LOGIN | 55 | Login com senha em texto | `src/common/packets.hpp:119` | `logclif_parse_reqauth_raw` `loginclif.cpp:266` | **1.1 obrigatório** |
| C→S | `0x01DB` | CA_REQ_HASH | 2 | Pede o "salt" para login com MD5 | `packets.hpp:335` | `logclif_parse_reqkey` `:378` | opcional |
| C→S | `0x01DD` | CA_LOGIN2 | 47 | Login com MD5(salt+senha) | `packets.hpp:347` | `logclif_parse_reqauth_md5` `:297` | opcional |
| C→S | `0x01FA` | CA_LOGIN3 | 48 | Igual a 0x01DD + 1 byte clientinfo | `packets.hpp:356` | idem | opcional |
| C→S | `0x027C` | CA_LOGIN4 | 60 | Igual a 0x01DD + MAC (13) | `packets.hpp:401` | idem | opcional |
| C→S | `0x0277` | CA_LOGIN_PCBANG | 84 | Login texto + IP(16) + MAC(13) | `packets.hpp:390` | `reqauth_raw` | não usar |
| C→S | `0x02B0` | CA_LOGIN_CHANNEL | 85 | Login texto + IP + MAC + is_gravity | `packets.hpp:454` | `reqauth_raw` | não usar |
| C→S | `0x0825` | CA_SSO_LOGIN_REQ | var (≥92) | Login por token (launcher); o token vira a senha | `packets.hpp:466` | `logclif_parse_reqauth_sso` `:329` | não usar |
| C→S | `0x0200` | CA_CONNECT_INFO_CHANGED | 26 | Keepalive (nome da conta, 24 bytes) | `packets.hpp:366` | `logclif_parse_keepalive` `:245` | **1.1** |
| C→S | `0x0204` | CA_EXE_HASHCHECK | 18 | MD5 do executável (só se `client_hash_check` ligado) | `packets.hpp:372` | `logclif_parse_updclhash` `:256` | opcional |
| C→S | `0x0ACF` | CT_AUTH | 68 | Pedido de OTP/token (stub, o servidor sempre responde "normal") | `packets.hpp:643` | `logclif_parse_otp_login` `:475` | não usar |
| S→C | `0x0AC4` | AC_ACCEPT_LOGIN | var: 64 + 160·n | Login OK: chaves de sessão + lista de char-servers | `packets.hpp:187-210` | `logclif_auth_ok` `:47` | **1.1** |
| S→C | `0x083E` | AC_REFUSE_LOGIN | 26 | Login recusado (código + data de desbloqueio) | `packets.hpp:236-242` | `logclif_auth_failed` `:170-237` | **1.1** |
| S→C | `0x0081` | SC_NOTIFY_BAN | 3 | Desconexão forçada / servidor fechado / já logado | `packets.hpp:323` | `logclif_sent_auth_result` `:34` | **1.1** |
| S→C | `0x01DC` | AC_ACK_HASH | var: 4 + 20 | Salt para o login MD5 (20 bytes) | `packets.hpp:340` | `logclif_reqkey_result` `:362` | opcional |
| S→C | `0x0AE3` | TC_RESULT | 34 | Resposta ao CT_AUTH (`type=0`, "S1000", "token") | `packets.hpp:649` | `logclif_otp_result` `:463` | não usar |

Pacote interno, **não é do cliente**: `0x2710` (char-server pedindo para se registrar no login, `loginclif.cpp:397-461`, tratado em `:544`).

## Layouts (offsets em bytes)

### C→S `0x0064` CA_LOGIN (55)
| Off | Tipo | Campo | Observação |
|---|---|---|---|
| 0 | u16 | packetType = 0x0064 | |
| 2 | u32 | version | Não é validado pelo rAthena. O cliente oficial manda o "service type"/versão; use `PACKETVER` ou 0 |
| 6 | char[24] | username | `\0` no final. Sufixo `_M`/`_F` cria conta se `new_account: yes` |
| 30 | char[24] | password | texto puro (o servidor aplica MD5 se `use_MD5_passwords: yes`) |
| 54 | u8 | clienttype | Repassado ao char-server; use 0 |

### C→S `0x01DB` → S→C `0x01DC` → C→S `0x01DD` (login com MD5, opcional)
1. Cliente manda `0x01DB` (só o opcode).
2. Servidor responde `0x01DC`: `[0]u16 opcode [2]i16 len=24 [4]char salt[20]` (`md5keylen = sizeof(md5key) = 20`, `src/login/login.hpp:47-48`).
3. Cliente manda `0x01DD` (47): `[2]u32 version [6]char user[24] [30]u8 md5[16] [46]u8 clienttype`, onde `md5` = MD5 binário de `salt + senha` (modo 1) **ou** `senha + salt` (modo 2). O servidor aceita os dois (`PASSWORDENC 3`, `src/login/login.cpp:425-463`).
4. Não funciona se `use_MD5_passwords: yes` (recusa com código 3). Também não cria contas `_M/_F`.

### S→C `0x0AC4` AC_ACCEPT_LOGIN (64 + 160·n)
| Off | Tipo | Campo | Observação |
|---|---|---|---|
| 0 | u16 | packetType = 0x0AC4 | |
| 2 | i16 | packetLength | 64 + 160 × número de char-servers |
| 4 | u32 | login_id1 | **Guardar** (chave de sessão, vai no `0x0065` e no `0x0436`) |
| 8 | u32 | AID | account id, **guardar** |
| 12 | u32 | login_id2 | **Guardar** |
| 16 | u32 | last_ip | sempre 0 |
| 20 | char[26] | last_login | sempre vazio |
| 46 | u8 | sex | 0 = feminino, 1 = masculino (`SEX_FEMALE/SEX_MALE` em `src/common/mmo.hpp`) |
| 47 | char[17] | token | token web (`WEB_AUTH_TOKEN_LENGTH`=17), só usado pelo web server |
| 64 | sub[n] | char_servers | 160 bytes cada, abaixo |

Cada char-server (`PACKET_AC_ACCEPT_LOGIN_sub`, `packets.hpp:188-196`):
| Off | Tipo | Campo | Observação |
|---|---|---|---|
| +0 | u32 | ip | bytes já em ordem `a.b.c.d` |
| +4 | u16 | port | little-endian normal |
| +6 | char[20] | name | nome do servidor (`server_name`, `conf/char_athena.conf:15`) |
| +26 | u16 | users | Com PACKETVER ≥ 20170726 é a **cor**: 0 tranquilo, 1 normal, 2 cheio, 3 lotado, 4 sem contagem (`src/login/login.cpp:465-481`) |
| +28 | u16 | type | 0 normal, 1 manutenção, 2 +18, 3 pago, 4 P2P (`src/login/login.hpp:70`) |
| +30 | u16 | new_ | 1 = mostrar como "novo" |
| +32 | u8[128] | unknown | zeros |

### S→C `0x083E` AC_REFUSE_LOGIN (26)
`[0]u16 opcode [2]u32 error [6]char unblock_time[20]` (data só preenchida para o código 6).

Códigos (`src/login/loginclif.cpp:180-207`; texto do servidor em `conf/msg_conf/login_msg.conf`):

| Código | Significado | Quando acontece no rAthena |
|---|---|---|
| 0 | ID não registrado | Conta não existe, conta de servidor (sexo `S`), ou criação `_M/_F` falhou (`login.cpp:326-334`) |
| 1 | Senha incorreta | `login.cpp:336-339`; conta para o ban de IP dinâmico |
| 2 | ID expirado | `expiration_time` passou (`login.cpp:341-344`) |
| 3 | Rejeitado pelo servidor | IP banido (`loginclif.cpp:522-531`), login MD5 com `use_MD5_passwords`, limite de registros |
| 4 | Bloqueado pela equipe de GM | `login.state = 5` |
| 5 | Executável desatualizado | Hash do cliente inválido/ausente (`login.cpp:358-388`) |
| 6 | Proibido logar até `%s` | Ban temporário (`unban_time`), data em `unblock_time` (`login.cpp:346-351`) |
| 7 | Servidor lotado | `state = 8` |
| 8 | Limite de contas da empresa | `state = 9` |
| 9 | Ban por DBA | `state = 10` |
| 10 | E-mail não confirmado | `state = 11` |
| 11 | Ban por GM | `state = 12` |
| 12 | Ban temporário (manutenção de BD) | `state = 13` |
| 13 | Auto bloqueio | `state = 14` |
| 14, 15 | Grupo não permitido | `state = 15/16` |
| 99 | ID apagado totalmente | `state = 100` |
| 100 | Info de login permanece em `%s` | `state = 101` |
| 101 | Bloqueado para investigação de hack | `state = 102` |
| 102 | Bloqueado para investigação de bug | `state = 103` |
| 103, 104 | Personagem sendo apagado | `state = 104/105` |
| outro | Erro desconhecido | |

> Regra: se a coluna `state` da tabela `login` for diferente de 0, o código enviado é `state - 1` (`src/login/login.cpp:353-356`).

### S→C `0x0081` SC_NOTIFY_BAN (3)
`[0]u16 opcode [2]u8 result`. Enviado pelo login em `logclif_auth_ok` (`loginclif.cpp:47-109`):

| result | Quando |
|---|---|
| 1 | Servidor fechado: servidor desligando, grupo da conta não permitido (`group_id_to_connect`/`min_group_id_to_connect`), **nenhum char-server online** |
| 8 | A conta ainda está online (o login manda o char-server derrubar a sessão antiga e você deve tentar de novo em alguns segundos) |

A tabela completa de códigos do `0x0081` (usada também pelo char e map) está em `packets/30-map-entrada.md`.

### C→S `0x0200` keepalive (26)
`[0]u16 opcode [2]char account_name[24]`. O servidor ignora o conteúdo (`loginclif.cpp:245-248`); serve só para o socket não cair por `stall_time`.

## Depois do login
1. Ao receber `0x0AC4`, o login cria um "auth node" e marca a conta online por `AUTH_TIMEOUT` (`loginclif.cpp:161-167`).
2. O cliente **fecha** a conexão com o login e abre TCP com o char-server escolhido (ip/porta do `0x0AC4`).
3. Continua em `packets/20-char.md`.
