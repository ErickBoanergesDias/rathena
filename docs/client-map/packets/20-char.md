# Char server (porta 6121): todos os pacotes com o cliente

Fonte: handlers em `src/char/char_clif.cpp` (tabela de registro `:1595-1617`, despacho `chclif_parse` `:1624-1718`), structs em `src/common/packets.hpp`, regras em `src/char/char.cpp` e `src/char/char_logif.cpp`.
Tamanhos conferidos com `sizeof`/`offsetof` compilando com `PACKETVER=20211103`.

**Total: 17 pacotes que o cliente pode enviar (CH) e 20 que o servidor envia (HC/SC), mais 1 resposta crua sem opcode.**

## Resumo

| Dir | Opcode | Nome | Tam | Uso | Struct (`src/common/packets.hpp`) | Handler / emissor (`src/char/char_clif.cpp` salvo indicação) | Etapa |
|---|---|---|---|---|---|---|---|
| C→S | `0x0065` | CH_ENTER | 17 | Entrar no char com as chaves do login | (lido à mão) | `chclif_parse_reqtoconnect` `:821` | **1.2** |
| S→C | — | (AID cru) | 4 | **Sem opcode**: 4 bytes com o account id, logo após `0x0065` | — | `:850-853` | **1.2** |
| S→C | `0x082D` | HC_ACCEPT_ENTER2 | 29 (var) | Info de slots (normal/premium/billing/total) | `:520` | `chclif_mmo_send082d` `:435` | **1.2** |
| S→C | `0x006B` | HC_ACCEPT_ENTER | var: 27 + 175·n | Lista de personagens (todos) | `:252` | `chclif_mmo_send006b` `:408` | **1.2** |
| S→C | `0x09A0` | HC_CHARLIST_NOTIFY | 6 | Quantas páginas de personagens existem | `:629` | `chclif_charlist_notify` `:393` | **1.2** |
| S→C | `0x020D` | HC_BLOCK_CHARACTER | var: 4 + 24·n | Personagens bloqueados (ban por char) e até quando | `:378-388` | `chclif_block_character` `:1480` | **1.6** |
| S→C | `0x08B9` | HC_SECOND_PASSWD_LOGIN | 12 | Estado do PIN (pede, cria, ok, errado...) | `:558` | `chclif_pincode_sendstate` `:160` | **1.3** |
| C→S | `0x09A1` | CH_CHARLIST_REQ | 2 | Pede a lista paginada | `:638` | `chclif_parse_req_charlist` `:893` | **1.2** |
| S→C | `0x0B72` | HC_ACK_CHARINFO_PER_PAGE | var: 4 + 175·n | Página de personagens (se vier com 3, vem outra vazia depois) | `:613-619` | `chclif_mmo_send099d` `:453` | **1.2** |
| C→S | `0x0187` | PING | 6 | Keepalive a cada ~12 s (`AID` u32) | `:329` | `chclif_parse_keepalive` `:1395` | **1.2** |
| C→S | `0x08C5` | CH_AVAILABLE_SECOND_PASSWD | 6 | Pede janela de PIN (`AID`) | `:581` | `chclif_parse_reqpincode_window` `:174` | 1.3 |
| C→S | `0x08B8` | CH_SECOND_PASSWD_ACK | 10 | Envia PIN (`AID`, `pin[4]` embaralhado) | `:551` | `chclif_parse_pincode_check` `:197` | 1.3 |
| C→S | `0x08BA` | CH_MAKE_SECOND_PASSWD | 10 | Cria PIN novo | `:566` | `chclif_parse_pincode_setnew` `:349` | 1.3 |
| C→S | `0x08BE` | CH_EDIT_SECOND_PASSWD | 14 | Troca PIN (antigo + novo) | `:573` | `chclif_parse_pincode_change` `:300` | 1.3 |
| C→S | `0x0A39` | CH_MAKE_CHAR | 36 | Criar personagem | `:134-144` | `chclif_parse_createnewchar` `:1250` | **1.4** |
| S→C | `0x0B6F` | HC_ACCEPT_MAKECHAR | 177 | Personagem criado (1 `CHARACTER_INFO`) | `:271-276` | `chclif_createnewchar` `:1237` | **1.4** |
| S→C | `0x006E` | HC_REFUSE_MAKECHAR | 3 | Criação recusada | `:285` | `chclif_createnewchar_refuse` `:1208` | **1.4** |
| C→S | `0x0827` | CH_DELETE_CHAR3_RESERVED | 6 | Excluir etapa 1: agendar exclusão | `:479` | `chclif_parse_char_delete2_req` `:588` | 1.5 |
| S→C | `0x0828` | HC_DELETE_CHAR3_RESERVED | 14 | Resultado do agendamento + segundos restantes | `:485` | `chclif_char_delete2_ack` `:530` | 1.5 |
| C→S | `0x0829` | CH_DELETE_CHAR3 | 12 | Excluir etapa 2: confirmar com data de nascimento `AAMMDD` | `:493` | `chclif_parse_char_delete2_accept` `:697` | 1.5 |
| S→C | `0x082A` | HC_DELETE_CHAR3 | 10 | Resultado da exclusão | `:500` | `chclif_char_delete2_accept_ack` `:556` | 1.5 |
| C→S | `0x082B` | CH_DELETE_CHAR3_CANCEL | 6 | Cancelar exclusão agendada | `:507` | `chclif_parse_char_delete2_cancel` `:753` | 1.5 |
| S→C | `0x082C` | HC_DELETE_CHAR3_CANCEL | 10 | Resultado do cancelamento | `:513` | `chclif_char_delete2_cancel_ack` `:577` | 1.5 |
| C→S | `0x01FB` | CH_DELETE_CHAR | 56 | Exclusão antiga, imediata, com e-mail/data (`key[50]`) | `:171-177` | `chclif_parse_delchar` `:1356` | opcional |
| S→C | `0x006F` | HC_ACCEPT_DELETECHAR | 2 | Exclusão antiga OK | `:291` | `chclif_delchar` `:1348` | opcional |
| S→C | `0x0070` | HC_REFUSE_DELETECHAR | 3 | Exclusão antiga recusada | `:296` | `chclif_refuse_delchar` `:1339` | opcional |
| C→S | `0x0066` | CH_SELECT_CHAR | 3 | Escolher personagem pelo slot | `:128` | `chclif_parse_charselect` `:1074` | **1.7** |
| S→C | `0x0AC5` | HC_NOTIFY_ZONESVR | 156 | Vá para este map-server (ip/porta/mapa) | `:302-311` | `chclif_send_map_data` `:902` | **1.7** |
| S→C | `0x0840` | HC_NOTIFY_ACCESSIBLE_MAPNAME | var: 4 + 20·n | Mapa do char está offline; escolha uma cidade | `:532-542` | `chclif_accessible_maps` `:1045` | 1.7 |
| C→S | `0x0841` | CH_SELECT_ACCESSIBLE_MAPNAME | 4 | Resposta: slot + índice da cidade | `:544` | `chclif_parse_select_accessible_map` `:923` | 1.7 |
| S→C | `0x006C` | HC_REFUSE_ENTER | 3 | Entrada recusada (erro 0 = "rejeitado pelo servidor") | `:265` | `chclif_reject` `:1586` | **1.2** |
| S→C | `0x0081` | SC_NOTIFY_BAN | 3 | Desconexão / já online / servidor fechado | `:323` | `chclif_send_auth_result` `:513` | **1.2** |
| C→S | `0x08D4` | CH_REQ_CHANGE_CHARACTER_SLOT | 8 | Mover personagem de slot | `:587` | `chclif_parse_moveCharSlot` `:72` | 1.8 |
| S→C | `0x0B70` | HC_ACK_CHANGE_CHARACTER_SLOT | 8 (var) | Resultado + movimentos restantes | `:595-602` | `chclif_moveCharSlotReply` `:58` | 1.8 |
| C→S | `0x028D` | CH_REQ_IS_VALID_CHARNAME | 34 | Renomear etapa 1: validar nome | `:411` | `chclif_parse_reqrename` `:1421` | 1.8 |
| S→C | `0x028E` | HC_ACK_IS_VALID_CHARNAME | 4 | 0 = nome inválido, 1 = ok | `:419` | `chclif_reqrename_response` `:1410` | 1.8 |
| C→S | `0x08FC` | CH_REQ_CHANGE_CHARNAME | 30 | Renomear etapa 2: aplicar | `:425-431` | `chclif_parse_ackrename` `:1547` | 1.8 |
| S→C | `0x08FD` | HC_ACK_CHANGE_CHARNAME | 6 | Resultado da renomeação | `:440-445` | `chclif_rename_response` `:1535` | 1.8 |

Pacote interno, **não é do cliente**: `0x2AF8` (map-server se registrando, `char_clif.cpp:786-818`, tratado em `:1705`).

## Fluxo de entrada no char-server

```
Cliente                               Char-server                         Login-server
  | TCP connect ip:porta do 0x0AC4         |                                     |
  |-- 0x0065 CH_ENTER (17) --------------->|                                     |
  |<-- AID cru (4 bytes, sem opcode) ------|                                     |
  |                                        |-- 0x2712 valida chaves ------------>|
  |                                        |<-- 0x2713 ok/falha -----------------|
  |   (falha) <-- 0x006C erro 0 -----------|                                     |
  |                                        |-- 0x2716 pede dados da conta ------>|
  |                                        |<-- 0x2717 e-mail, slots, PIN... ----|
  |   (lotado/manutenção) <-- 0x006C 0 ----|                                     |
  |<-- 0x082D slots -----------------------|                                     |
  |<-- 0x006B lista de chars --------------|                                     |
  |<-- 0x09A0 nº de páginas ---------------|                                     |
  |<-- 0x020D chars bloqueados ------------|  (repete a cada 10 s se houver)     |
  |<-- 0x08B9 estado do PIN ---------------|                                     |
  |-- 0x09A1 pede lista paginada --------->|                                     |
  |<-- 0x0B72 página(s) -------------------|                                     |
  |-- 0x0187 ping a cada 12 s ------------>|                                     |
```
Referências: `chclif_parse_reqtoconnect` `char_clif.cpp:821-891`, `char_auth_ok` `char.cpp:1976-2006`, `chlogif_parse_ackaccreq` `char_logif.cpp:292-327`, `chlogif_parse_reqaccdata` `char_logif.cpp:330-371`, `chclif_mmo_char_send` `char_clif.cpp:477-490`, `chlogif_pincode_start` `char_logif.cpp:52-88`.

**Importante para o Unity:** os pacotes `0x082D`, `0x006B`, `0x09A0`, `0x020D` e `0x08B9` chegam em sequência, possivelmente no mesmo segmento TCP. O leitor precisa ler opcode → tamanho (fixo ou campo de 2 bytes) → corpo, em loop.

Se o pincode estiver ligado, **nenhum pacote além de** `0x0065`, `0x0187`, `0x08B8`, `0x08BE`, `0x08C5`, `0x09A1` é aceito até o PIN estar correto; caso contrário a conexão cai (`char_clif.cpp:1655-1699`).

## Layouts (offsets em bytes)

### C→S `0x0065` CH_ENTER (17)
| Off | Tipo | Campo |
|---|---|---|
| 0 | u16 | 0x0065 |
| 2 | u32 | AID (do `0x0AC4`) |
| 6 | u32 | login_id1 |
| 10 | u32 | login_id2 |
| 14 | u16 | desconhecido (envie 0) |
| 16 | u8 | sex (do `0x0AC4`; precisa bater, `char_logif.cpp:307`) |

### `CHARACTER_INFO` (175 bytes) — usado em `0x006B`, `0x0B72`, `0x0B6F`
Definição `src/common/packets.hpp:31-117`, preenchido em `char_mmo_char_tobuf` `src/char/char.cpp:1774-1872`.

| Off | Tipo | Campo | Significado |
|---|---|---|---|
| 0 | u32 | GID | char id (CID) |
| 4 | i64 | exp | EXP base |
| 12 | i32 | money | zeny |
| 16 | i64 | jobexp | EXP de classe |
| 24 | i32 | joblevel | nível de classe |
| 28 | i32 | bodystate | sempre 0 |
| 32 | i32 | healthstate | sempre 0 |
| 36 | i32 | effectstate | `option` (montaria, carrinho, etc.) |
| 40 | i32 | virtue | karma |
| 44 | i32 | honor | manner |
| 48 | i16 | jobpoint | pontos de status livres |
| 50 | i64 | hp | |
| 58 | i64 | maxhp | |
| 66 | i64 | sp | |
| 74 | i64 | maxsp | |
| 82 | i16 | speed | velocidade de andar (150 padrão) |
| 84 | i16 | job | classe (0 = Aprendiz, 4218 = Invocador/Doram) |
| 86 | i16 | head | estilo de cabelo |
| 88 | i16 | body | 0/1 (traje alternativo de 2ª classe) |
| 90 | i16 | weapon | sprite da arma (0 se montado) |
| 92 | i16 | level | nível base |
| 94 | i16 | sppoint | pontos de habilidade |
| 96 | i16 | accessory | chapéu baixo |
| 98 | i16 | shield | escudo |
| 100 | i16 | accessory2 | chapéu alto |
| 102 | i16 | accessory3 | chapéu meio |
| 104 | i16 | headpalette | cor do cabelo |
| 106 | i16 | bodypalette | cor da roupa |
| 108 | char[24] | name | nome |
| 132 | u8 ×6 | Str, Agi, Vit, Int, Dex, Luk | atributos |
| 138 | u8 | CharNum | **slot** |
| 139 | u8 | hairColor | cor do cabelo (u8) |
| 140 | i16 | bIsChangedCharName | 0 = pode renomear, 1 = não |
| 142 | char[16] | mapName | último mapa (`xxx.gat`) |
| 158 | i32 | DelRevDate | 0 ou **segundos restantes** para exclusão |
| 162 | i32 | robePalette | capa |
| 166 | i32 | chr_slot_changeCnt | movimentos de slot disponíveis |
| 170 | i32 | chr_name_changeCnt | 1 = renomear disponível |
| 174 | u8 | sex | 0 F, 1 M |

### S→C `0x082D` HC_ACCEPT_ENTER2 (29, var)
`[2]i16 len=29 [4]u8 normal(MIN_CHARS) [5]u8 premium [6]u8 billing [7]u8 producible(char_slots) [8]u8 total(MAX_CHARS) [9]char extension[20]`.

### S→C `0x006B` HC_ACCEPT_ENTER (27 + 175·n)
`[2]i16 len [4]u8 total(MAX_CHARS=15) [5]u8 premium_start(MIN_CHARS) [6]u8 premium_end [7]char extension[20] [27]CHARACTER_INFO[n]`.

### S→C `0x09A0` HC_CHARLIST_NOTIFY (6)
`[2]u32 total_pages` = `max(char_slots / 3, 1)`.

### S→C `0x0B72` HC_ACK_CHARINFO_PER_PAGE (4 + 175·n)
`[2]i16 len [4]CHARACTER_INFO[n]`. Se uma página tiver exatamente 3 personagens, o servidor manda logo depois uma página vazia (len = 4) para o cliente oficial finalizar (`char_clif.cpp:464-470`).

### S→C `0x020D` HC_BLOCK_CHARACTER (4 + 24·n)
`[2]i16 len` + n × `{ u32 CID; char unblock_time[20] }` (`"AAAA-MM-DD HH:MM:SS"`). Reenviado a cada 10 s enquanto existir char bloqueado (`char_clif.cpp:1480-1518`). Personagem bloqueado não pode ser selecionado (o servidor responde `0x006C`).

### S→C `0x08B9` HC_SECOND_PASSWD_LOGIN (12)
`[2]u32 seed [6]u32 AID [10]u16 state`. Estados (`src/char/char.hpp:112-130`, comentário em `char_clif.cpp:147-159`):

| state | Nome | O que o cliente faz |
|---|---|---|
| 0 | PINCODE_OK / PASSED | PIN desligado ou correto: libera a seleção |
| 1 | PINCODE_ASK | Pedir PIN → `0x08B8` |
| 2 | PINCODE_NOTSET | Criar PIN → `0x08BA` |
| 3 | PINCODE_EXPIRED | Trocar PIN → `0x08BE` |
| 4 | PINCODE_NEW | Criar PIN → `0x08BA` |
| 5 | PINCODE_ILLEGAL | PIN inválido (repetido/sequencial), pedir outro |
| 8 | PINCODE_WRONG | PIN errado; depois de `pincode_maxtry` (3) erros o login é avisado |

**Embaralhamento do PIN** (o cliente envia os dígitos já trocados usando o `seed`): veja `char_pincode_decrypt` em `src/char/char.cpp:2153-2190`. O cliente precisa fazer a operação inversa: gerar a mesma tabela `tab[0..9]` a partir do seed e, para cada dígito `d` digitado, enviar o índice `i` tal que `tab[i] == d`.

### C→S `0x0A39` CH_MAKE_CHAR (36)
| Off | Tipo | Campo |
|---|---|---|
| 0 | u16 | 0x0A39 |
| 2 | char[24] | name |
| 26 | u8 | slot |
| 27 | u16 | hair_color |
| 29 | u16 | hair_style |
| 31 | u32 | job (0 = Aprendiz, 4218 = Doram/Invocador; permitido por `allowed_job_flag`) |
| 35 | u8 | sex (0 F, 1 M) |

Os atributos não são enviados nesta versão: todos começam em 1 e o personagem recebe `start_status_points` (`char.cpp:1443-1446`).

### S→C `0x006E` HC_REFUSE_MAKECHAR (3) — `[2]u8 error`
Mapeamento em `chclif_createnewchar_refuse` (`char_clif.cpp:1208-1235`), causas em `char_make_new_char` (`char.cpp:1394-1525`) e `char_check_char_name` (`char.cpp:1334-1388`):

| error | Mensagem do cliente | Causas no rAthena |
|---|---|---|
| 0x00 | Nome já existe | nome repetido, ou igual ao `wisp_server_name` |
| 0xFF | Criação negada | `char_new: no`; nome vazio, curto (< 4), com caractere proibido ou começando com `#`; sexo inválido; limite de chars; slot ocupado; job não permitido; erro SQL |
| 0x01 | Menor de idade | (não usado hoje) |
| 0x02 | Símbolos proibidos no nome | (não usado hoje; o servidor manda 0xFF) |
| 0x03 | Não elegível para este slot | slot ≥ `char_slots` |

### Exclusão em 2 etapas (`0x0827` / `0x0829` / `0x082B`)
- `0x0827` (6): `[2]u32 CID`. Resposta `0x0828` (14): `[2]u32 CID [6]i32 result [10]u32 date` (segundos até poder confirmar).
  - result: 1 ok, 0 já agendado/erro, 3 erro de BD/char não encontrado, 4 precisa sair da guilda, 5 precisa sair da party (`char_clif.cpp:522-663`).
- `0x0829` (12): `[2]u32 CID [6]char birthdate[6]` no formato `AAMMDD` (vazio se a conta não tem data). Resposta `0x082A` (10): `[2]u32 CID [6]i32 result`.
  - result: 1 ok (e a lista é reenviada antes), 2 bloqueado por config (nível/party/guild), 3 erro BD/não encontrado, 4 ainda não chegou a hora, 5 data de nascimento errada (`char_clif.cpp:545-750`).
- `0x082B` (6): `[2]u32 CID`. Resposta `0x082C` (10): result 1 ok, 2 erro.

### Exclusão antiga `0x01FB` (56) → `0x006F` ou `0x0070`
`[2]u32 CID [6]char key[50]` (e-mail ou data, conforme `char_del_option`). `0x0070` error: 0 e-mail/data incorretos ou bloqueado, 1 slot inválido, 2 em party/guild (`char_clif.cpp:1330-1391`).

### C→S `0x0066` CH_SELECT_CHAR (3) → `0x0AC5`
`[2]u8 slot`. Resposta normal `0x0AC5` (156): `[2]u32 CID [6]char mapname[16] [22]u32 ip [26]u16 port [28]char domain[128]` (`char_clif.cpp:902-921`). Depois disso o char cria um auth node e o cliente **fecha** o socket do char e conecta no map (`packets/30-map-entrada.md`).

Respostas alternativas (`char_clif.cpp:1074-1206`):
- Nenhum map-server com mapas carregados, ou o mapa do personagem não está em nenhum map-server → `0x0840` com as cidades disponíveis (`status` 0 = disponível, 1 = indisponível; lista em `char_clif.cpp:32-45`). O cliente responde `0x0841` `[2]i8 slot [3]i8 mapnumber`.
- Slot vazio/marcado para exclusão, char bloqueado, erro ao carregar → `0x006C` erro 0.
- Map-server caiu no meio → `0x0081` result 1.

### `0x08D4` mover slot (8) → `0x0B70` (8)
Envio: `[2]u16 slot_before [4]u16 slot_after [6]u16 remaining`. Resposta: `[2]i16 len=8 [4]u16 reason (0 ok, 1 falhou) [6]u16 moves restantes`; em caso de sucesso a lista inteira é reenviada (`char_clif.cpp:58-144`).

### Renomear: `0x028D` (34) → `0x028E` (4), depois `0x08FC` (30) → `0x08FD` (6)
- `0x028D`: `[2]u32 AID [6]u32 CID [10]char new_name[24]`. `0x028E`: `[2]u16 result` (0 inválido, 1 ok).
- `0x08FC`: `[2]u32 CID [6]char new_name[24]`. `0x08FD`: `[2]u32 result`: 0 ok, 1 já renomeado, 2 dados incorretos, 3 falhou, 4 nome em uso, 5 sair da guilda, 6 sair da party, 7 nome longo, 8 caracteres inválidos, 9 proibido, 10 erro desconhecido (`char_clif.cpp:1520-1583`).

### S→C `0x006C` HC_REFUSE_ENTER (3)
`[2]u8 error`. O rAthena só usa **0** ("rejeitado pelo servidor"). Acontece quando: chaves do login inválidas, login-server offline, servidor desligando, `max_connect_user` atingido ou `char_maintenance` (para quem não é GM), seleção de char inválida (`char_clif.cpp:1585-1593`).

### S→C `0x0081` SC_NOTIFY_BAN no char (3)
| result | Quando (char-server) |
|---|---|
| 1 | Servidor fechado (map-server sumiu na seleção) |
| 2 | Alguém logou com esta conta (kick vindo do login, `char_logif.cpp:582-616`) |
| 8 | Conta já está online / já existe outra conexão no char (`char.cpp:1976-1996`) |

## Voltando do mapa para a seleção de personagem
Quando o jogador pede "trocar personagem" no mapa (`0x00B2` tipo 1 → `0x00B3`), o cliente reconecta no char com o mesmo `0x0065`. O char encontra o auth node criado pelo map e **pula** a validação no login e o PIN (`char_clif.cpp:863-872`).
