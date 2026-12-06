# Fluxo completo de entrada: do login até o personagem no mapa

Visão de cima, com as três conexões TCP. Detalhes de cada pacote estão nos arquivos de `packets/`.

```
 ┌──────────── LOGIN 6900 ────────────┐
 │ C→ 0x0064 CA_LOGIN (55)             │  usuário + senha
 │ ←S 0x0AC4 aceito  ──► guarda AID, login_id1, login_id2, sexo, lista de servidores
 │ ←S 0x083E recusado (código + data)  │  senha errada, banido, expirado…
 │ ←S 0x0081 (1 servidor fechado,      │
 │            8 conta ainda online)    │
 └─────────── fecha o socket ──────────┘
                 │ usuário escolhe um servidor da lista
 ┌──────────── CHAR 6121 ─────────────┐
 │ C→ 0x0065 CH_ENTER (17)             │  AID, login_id1, login_id2, 0, sexo
 │ ←S 4 bytes crus = AID               │  (sem opcode!)
 │ ←S 0x006C recusado / 0x0081         │
 │ ←S 0x082D, 0x006B, 0x09A0, 0x020D   │  slots, personagens, páginas, bloqueados
 │ ←S 0x08B9 estado do PIN             │  0 = liberado
 │ C→ 0x09A1  ←S 0x0B72                │  lista paginada
 │ C→ 0x0187 a cada 12 s               │  keepalive
 │ [PIN] 0x08C5/0x08B8/0x08BA/0x08BE ↔ 0x08B9
 │ [Criar]   0x0A39 → 0x0B6F | 0x006E
 │ [Excluir] 0x0827 → 0x0828 ; 0x0829 → 0x082A ; 0x082B → 0x082C
 │ [Mover slot] 0x08D4 → 0x0B70 ; [Renomear] 0x028D → 0x028E ; 0x08FC → 0x08FD
 │ C→ 0x0066 seleciona slot            │
 │ ←S 0x0AC5 vá para ip:porta, mapa    │  (ou 0x0840 escolha cidade → 0x0841)
 └─────────── fecha o socket ──────────┘
 ┌──────────── MAP 5121 ──────────────┐
 │ C→ 0x0436 CZ_ENTER2 (23)            │  AID, CID, login_id1, tick, sexo
 │ ←S 0x0283 AID                       │
 │ ←S 0x02EB aceito (x, y, dir)        │  ou 0x0081 / 0x006A / 0x0074
 │ [carrega o mapa no Unity]           │
 │ C→ 0x007D LoadEndAck                │
 │ ←S status, inventário, unidades…    │  (Etapa 2)
 │ C→ 0x0360 ↔ ←S 0x007F               │  sincronizar tempo / keepalive
 │ C→ 0x00B2 tipo 1 → ←S 0x00B3        │  voltar para a seleção (reabre CHAR com 0x0065)
 │ C→ 0x018A → ←S 0x018B               │  sair do jogo
 └─────────────────────────────────────┘
```

## Tokens e chaves de sessão (o que guardar e onde usar)

| Valor | Vem de | Usado em | Validado por |
|---|---|---|---|
| `AID` (account id) | `0x0AC4` offset 8 | `0x0065`, `0x0187`, PIN (`0x08B8`…), `0x0436` | login (via `0x2712`) e char |
| `login_id1` | `0x0AC4` offset 4 | `0x0065`, `0x0436` | login (no char) e char (no map, `0x2AFC`) |
| `login_id2` | `0x0AC4` offset 12 | `0x0065` | login |
| `sex` | `0x0AC4` offset 46 | `0x0065`, `0x0436` | login e map |
| `web token` (17 bytes) | `0x0AC4` offset 47 | só HTTP do web server (`src/web/`) | web server |
| `CID` (char id) | `CHARACTER_INFO.GID` e `0x0AC5` offset 2 | `0x0436`, exclusão, renomear | char/map |
| `pincode seed` | `0x08B9` offset 2 | embaralhar os dígitos do PIN | char |

As chaves valem por pouco tempo: o login guarda o "auth node" por `AUTH_TIMEOUT` = 30 s (`src/login/login.hpp:148`). Demorar demais entre `0x0AC4` e `0x0065` faz o char recusar com `0x006C`.

## Falhas de conexão (TCP) que o Unity deve tratar

| Situação | Sintoma | Mensagem sugerida |
|---|---|---|
| Servidor desligado / porta errada | `SocketException` ConnectionRefused | "Não foi possível conectar ao servidor." |
| IP do char/map errado (config `char_ip`/`map_ip`/`subnet_athena.conf`) | timeout ao conectar no char/map | "Servidor de personagens/mapa indisponível." |
| Servidor fechou o socket sem pacote | leitura retorna 0 bytes | "Conexão encerrada pelo servidor." |
| Pacote desconhecido/tamanho errado enviado pelo cliente | servidor fecha (log no console do servidor) | tratar como bug do cliente; registrar opcode enviado |
| 60 s sem enviar nada | servidor fecha (`stall_time`) | implementar keepalive |
| IP bloqueado (ban dinâmico/ip rules) | login responde `0x083E` 3 e fecha | "Rejeitado pelo servidor." |
