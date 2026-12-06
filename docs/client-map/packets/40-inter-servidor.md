# Pacotes entre servidores (o cliente Unity NÃO implementa)

Estes pacotes trafegam só entre login, char e map. Estão aqui para você entender **por que** uma resposta demora ou falha (ex.: o char só responde depois que o login confirma as chaves).

Documentação oficial do rAthena: `doc/packet_interserv.txt` (3068 linhas, organizado por opcode, com layout de cada um).

| Faixa | Ligação | Quem processa (switch) | Qtde de `case` |
|---|---|---|---|
| `0x2710`-`0x2711` | char → login: registrar char-server | `logclif_parse_reqcharconnec` `src/login/loginclif.cpp:397` / `chlogif_parse_ackconnect` `src/char/char_logif.cpp:272` | — |
| `0x2712`-`0x2742` | char → login | `logchrif_parse` `src/login/loginchrif.cpp:776` | 20 |
| `0x2711`-`0x2743` | login → char | `chlogif_parse` `src/char/char_logif.cpp:750` | 11 |
| `0x2AF8`-`0x2B2x` | map → char | `chmapif_parse` `src/char/char_mapif.cpp:1398` | 28 |
| `0x2AF9`-`0x2B2x` | char → map | `chrif_parse` `src/map/chrif.cpp:1720` | 25 |
| `0x3000`-`0x30xx` / `0x3800`-`0x38xx` | map ↔ inter (party, guild, storage, mail, etc. dentro do char-server) | `inter_parse_frommap` `src/char/inter.cpp` / `intif_parse` `src/map/intif.cpp:3764` | 9 / 76 |

## Os que importam para entender a Etapa 1

| Opcode | Direção | O que faz | Onde |
|---|---|---|---|
| `0x2712` | char → login | "Este cliente (AID, login_id1, login_id2, sexo, IP) é válido?" | enviado em `src/char/char_clif.cpp:876-884` |
| `0x2713` | login → char | Resposta ok/falha → char manda lista ou `0x006C` | `src/char/char_logif.cpp:292-327` |
| `0x2716` / `0x2717` | char ↔ login | Pede/recebe dados da conta: e-mail, slots, data de nascimento, PIN, VIP | `src/char/char_logif.cpp:237-244`, `:330-371` |
| `0x2734` | login → char | "Derrube esta conta" (login duplicado) → cliente recebe `0x0081` 2 | `src/char/char_logif.cpp:582-616` |
| `0x2731` | login → char | Conta banida/estado mudou → derruba o jogador | `src/char/char_logif.cpp:565-580` |
| `0x2738` / `0x2739` | char → login | Salvar PIN novo / avisar PIN errado demais | `src/char/char_logif.cpp:31-50` |
| `0x2AFC` / `0x2AFD` | map ↔ char | Validação do jogador que mandou `0x0436` e entrega dos dados do personagem | `src/map/chrif.cpp:603`, `:1772` |
| `0x2B0A` | map → char | Pedido de voltar à seleção de personagem | `src/map/chrif.cpp:617` |
