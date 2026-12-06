# PROGRESS: roteiro do cliente Unity 6.3 LTS (6000.3.20f1) para o rAthena

Roteiro para fazer **junto**, um passo por vez. Cada passo tem: objetivo, pacotes, como testar e o que conta como pronto. Marque `- [x]` quando terminar e anote a data/observação na linha.

**PACKETVER alvo: 20211103 (RagexeRE).** Todas as decisões que dependem disso estão em [`00-protocolo-e-decisoes.md`](00-protocolo-e-decisoes.md#decisões-que-dependem-do-packetver-já-resolvidas-para-20211103). Se mudar o PACKETVER, revise os passos marcados com 🔢.

Legenda: 🔢 depende do PACKETVER · ⚙️ depende de config do servidor · 🧪 teste sugerido

---

## Etapa 0 — Preparação (sem Unity ainda)

- [ ] **0.1 Servidor rodando localmente.** Compilar e subir login, char e map (`./athena-start start` no Linux ou `runserver.bat` no Windows), com MySQL e `sql-files/main.sql` importado.
  - Pronto quando: o console do map mostra `Using packet version: 20211103` e `Packet Obfuscation: Enabled. Keys: 0x00000000…` (`src/map/clif.cpp:25844-25848`).
- [ ] **0.2 Conta de teste.** Inserir na tabela `login` ou ligar `new_account: yes` em `conf/import/login_conf.txt` e logar com `usuario_M`. ⚙️
- [ ] **0.3 Simplificar o começo.** Em `conf/import/char_conf.txt`: `pincode_enabled: no` (religamos no passo 1.3). ⚙️
- [ ] **0.4 Ferramenta de inspeção.** Instalar Wireshark (filtro `tcp.port in {6900 6121 5121}`) para ver os bytes reais. Opcional: descomentar `DUMP_UNKNOWN_PACKET`/`DUMP_INVALID_PACKET` em `src/config/packets.hpp:70-76` e recompilar para o servidor mostrar o que recebeu de errado.

## Etapa 1 — Login, seleção e criação de personagem, entrada no mapa

### 1.0 Base de rede no Unity (sem tela ainda)
- [ ] **1.0.1 Projeto e pastas.** Criar o projeto Unity 6.3 LTS e uma pasta `Assets/Scripts/Net/`.
- [ ] **1.0.2 `PacketWriter` / `PacketReader`.** Little-endian, `WriteFixedString(texto, tamanho)` com `\0`, leitura de `u8/u16/u32/i64` e strings fixas. 🧪 Teste unitário: montar `0x0064` e conferir 55 bytes.
- [ ] **1.0.3 `RoConnection`.** `TcpClient` assíncrono, fila de envio (um `Write` por pacote inteiro), thread/Task de leitura que corta o fluxo em pacotes e entrega na main thread (ex.: `ConcurrentQueue` lida no `Update`).
- [ ] **1.0.4 Tabela de tamanhos.** Dicionário `opcode → tamanho` (`-1` = variável, lê `u16` nos bytes 2-3). Começar com os pacotes de `packets/10-login.md`, `20-char.md`, `30-map-entrada.md`; depois importar as tabelas 31/32. Opcode desconhecido = logar em hex e **parar** (não dá para saber o tamanho).
- [ ] **1.0.5 Keepalive genérico.** Timer por conexão (login `0x0200`, char `0x0187` a cada 12 s, map `0x0360` a cada 10 s).
- Pronto quando: um teste no Editor conecta em `127.0.0.1:6900` e o console do login mostra a conexão.

### 1.1 Login
- [ ] **1.1.1 Enviar `0x0064` CA_LOGIN (55).** Layout em `packets/10-login.md` (seção CA_LOGIN). 🔢
- [ ] **1.1.2 Tratar `0x0AC4` AC_ACCEPT_LOGIN (64 + 160·n).** Guardar `AID`, `login_id1`, `login_id2`, `sex`, token; montar lista de servidores (nome, cor de lotação, tipo, novo). 🔢
- [ ] **1.1.3 Tratar `0x083E` AC_REFUSE_LOGIN (26).** Mostrar mensagem em português para cada código (tabela no `10-login.md`), com a data para o código 6. 🔢
- [ ] **1.1.4 Tratar `0x0081` no login** (1 servidor fechado / nenhum char-server; 8 conta ainda online → "tente novamente em alguns segundos").
- [ ] **1.1.5 Tela de login** (usuário, senha, lembrar usuário) e **tela de seleção de servidor**.
- [ ] **1.1.6 Falhas de TCP** (servidor desligado, queda): mensagens da tabela em `01-fluxo-de-entrada.md`.
- 🧪 Testes: senha errada (1), usuário inexistente (0), conta banida temporariamente (`@ban` ou `unban_time` no SQL → 6 com data), `state=5` no SQL (4), desligar o char-server e logar (0x0081 1), logar duas vezes (8).
- Opcional depois: login MD5 (`0x01DB` → `0x01DC` → `0x01DD`).

### 1.2 Entrar no char-server e listar personagens
- [ ] **1.2.1 Conectar no ip/porta escolhidos e enviar `0x0065` (17).**
- [ ] **1.2.2 Ler os 4 bytes crus do AID** antes de qualquer pacote (caso especial no leitor).
- [ ] **1.2.3 Tratar `0x082D`, `0x006B`, `0x09A0`, `0x020D`, `0x08B9`** (mesmo que só para registrar). Decodificar `CHARACTER_INFO` (175 bytes). 🔢
- [ ] **1.2.4 Enviar `0x09A1` e tratar `0x0B72`** (inclusive a página vazia extra quando vem com 3). 🔢
- [ ] **1.2.5 Tratar `0x006C` (erro 0) e `0x0081` (1, 2, 8) no char.**
- [ ] **1.2.6 Tela de seleção**: 15 slots, mostrando nome, classe, nível, mapa, e slots vazios. (Visual do personagem fica para a Etapa 2; use texto ou um placeholder.)
- 🧪 Testes: esperar > 30 s entre login e char (deve recusar), `char_maintenance: 1` (recusa para não-GM).

### 1.3 PIN (código de 4 dígitos) ⚙️
- [ ] **1.3.1 Religar `pincode_enabled: yes`.**
- [ ] **1.3.2 Tratar estados do `0x08B9`** (0 liberado, 1 pedir, 2/4 criar, 3 trocar, 5 inválido, 8 errado).
- [ ] **1.3.3 Embaralhar os dígitos com o `seed`** (inverso de `char_pincode_decrypt`, `src/char/char.cpp:2153-2190`). 🧪 Teste unitário: para um seed fixo, `decrypt(encrypt(pin)) == pin`.
- [ ] **1.3.4 Enviar `0x08BA` (criar), `0x08B8` (confirmar), `0x08BE` (trocar).** Teclado numérico na tela.
- 🧪 Testes: PIN sequencial `1234` (estado 5), PIN errado 3 vezes.

### 1.4 Criar personagem
- [ ] **1.4.1 Tela de criação**: nome, cabelo (estilo/cor), sexo, classe (Aprendiz ou Doram se `allowed_job_flag` permitir).
- [ ] **1.4.2 Enviar `0x0A39` (36).** 🔢
- [ ] **1.4.3 Tratar `0x0B6F` (177)** → inserir o novo `CHARACTER_INFO` no slot. 🔢
- [ ] **1.4.4 Tratar `0x006E`** com mensagens: 0x00 nome em uso, 0xFF negado, 0x03 slot não permitido.
- 🧪 Testes: nome com 3 letras, nome repetido, `char_new: no`.

### 1.5 Excluir personagem
- [ ] **1.5.1 Agendar: `0x0827` → `0x0828`** (mostrar contagem regressiva com `date` em segundos; `DelRevDate` no `CHARACTER_INFO`).
- [ ] **1.5.2 Confirmar: `0x0829` (data de nascimento `AAMMDD`) → `0x082A`.** Recarregar lista.
- [ ] **1.5.3 Cancelar: `0x082B` → `0x082C`.**
- [ ] **1.5.4 Mensagens de erro** (guilda, party, tempo, data errada).
- 🧪 Teste rápido: `char_del_delay: 10` em `conf/import/char_conf.txt`.

### 1.6 Personagem bloqueado
- [ ] **1.6.1 Tratar `0x020D`**: marcar slot como bloqueado até a data (reenviado a cada 10 s) e impedir seleção.
- 🧪 Teste: `@charban` / coluna `unban_time` do char.

### 1.7 Selecionar personagem e ir para o mapa
- [ ] **1.7.1 Enviar `0x0066` (slot).**
- [ ] **1.7.2 Tratar `0x0AC5`**: guardar CID, nome do mapa, ip/porta do map. 🔢
- [ ] **1.7.3 Tratar `0x0840`/`0x0841`** (escolher cidade quando o mapa está offline).
- [ ] **1.7.4 Conectar no map e enviar `0x0436` (23 bytes)**. 🔢 (o erro mais comum: mandar 19 bytes de versões antigas)
- [ ] **1.7.5 Tratar `0x0283`, `0x02EB` (decodificar x, y, dir), `0x0081`, `0x006A`, `0x0074`.**
- [ ] **1.7.6 Carregar uma cena placeholder** (plano com grid) com o nome do mapa e enviar `0x007D`.
- [ ] **1.7.7 Consumir sem travar** a enxurrada de pacotes pós-`0x007D` (usar as tabelas 31/32 para tamanhos; só logar o que não for tratado).
- [ ] **1.7.8 Tempo e ping**: `0x0360` → `0x007F`; responder `0x0B1D` com `0x0B1C`.
- Pronto quando: o personagem "existe" no mapa por 5 minutos sem cair, e o log mostra os opcodes recebidos.

### 1.8 Extras da seleção (opcional)
- [ ] **1.8.1 Mover slot** `0x08D4` → `0x0B70`.
- [ ] **1.8.2 Renomear** `0x028D` → `0x028E`, `0x08FC` → `0x08FD`.

### 1.9 Sair e voltar
- [ ] **1.9.1 Voltar à seleção**: `0x00B2` tipo 1 → `0x00B3` → reconectar no char com `0x0065` (sem PIN de novo).
- [ ] **1.9.2 Sair do jogo**: `0x018A` → `0x018B` (0 pode sair, 1 aguarde).
- [ ] **1.9.3 Desconexões forçadas**: mostrar mensagem para cada código do `0x0081` (tabela em `packets/30-map-entrada.md`). 🧪 `@kick` (15), logar a mesma conta em outro cliente (2).

---

## Etapa 2 — Mundo (resumo; detalhar quando chegarmos aqui)
Catálogos: [`packets/31-map-cliente-para-servidor.md`](packets/31-map-cliente-para-servidor.md) e [`packets/32-map-servidor-para-cliente.md`](packets/32-map-servidor-para-cliente.md). Antes de cada passo, ler a função "Enviado por"/"Handler" citada e acrescentar um arquivo `packets/3x-<tema>.md` com os layouts, como foi feito na Etapa 1.

- [ ] **2.1 Dados de mapa do cliente**: ler `.gat` (células andáveis/altura) e `.rsw/.gnd` dos GRF, ou começar só com a grade do `.gat`.
- [ ] **2.2 Status do próprio personagem**: `clif_initialstatus` (`clif.cpp:4122`), `clif_updatestatus` (`:3636`), pacotes `ZC_PAR_CHANGE`/`ZC_LONGPAR_CHANGE`.
- [ ] **2.3 Andar**: enviar `0x035F` (CZ_REQUEST_MOVE2, 5 bytes), tratar `0x0087` (ZC_NOTIFY_PLAYERMOVE), `0x0088` (parar); pathfinding como `src/map/path.cpp`.
- [ ] **2.4 Outras unidades**: aparecer/andar/sumir (`clif_set_unit_idle`/`clif_spawn_unit`/`clif_set_unit_walking`, `clif.cpp:1040-1400`; `0x0080` sumir).
- [ ] **2.5 Chat**: falar (`clif_parse_GlobalMessage`), sussurro, mensagens do sistema.
- [ ] **2.6 Inventário e equipamentos**: `clif_inventorylist` (`clif.cpp:3061`), usar/equipar/desequipar/soltar/pegar.
- [ ] **2.7 NPCs**: clicar, diálogo, menu, próximo, fechar, lojas.
- [ ] **2.8 Combate**: atacar (`0x0437` ActionRequest), dano, morte, renascer (`0x00B2` tipo 0).
- [ ] **2.9 Habilidades**: lista (`clif_skillinfoblock` `:5695`), usar em alvo/chão, efeitos.
- [ ] **2.10 Social e o resto**: party, guilda, amigos, troca, armazém, correio, lojas de jogador, pets/homúnculos.

## Registro de decisões
| Data | Decisão | Motivo |
|---|---|---|
| 2026-12-06 | Alvo PACKETVER 20211103 RE, sem ofuscação | É o padrão do fork; chaves zeradas para > 2018-03-07 |
| 2026-12-06 | Começar com PIN desligado e religar no passo 1.3 | Evita bloqueio de pacotes no char enquanto o básico não funciona |
| 2026-12-06 | Login em texto (`0x0064`) primeiro; MD5 depois, opcional | `use_MD5_passwords: no` por padrão e o servidor aceita ambos |
