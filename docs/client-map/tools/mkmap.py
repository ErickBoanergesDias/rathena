import re,sys,os,collections
R=os.environ.get('REPO','.'); G=os.environ['GEN_DIR']; OUT=sys.argv[1]; PV=os.environ.get('PV','20211103')
clif=open(R+'/src/map/clif.cpp',encoding='latin-1').read().split('\n')
# function start lines
funcs=[]
for i,l in enumerate(clif):
    m=re.match(r'^(?:static\s+)?(?:inline\s+)?(?:void|int32|bool|int|static void|TIMER_FUNC)\s*\(?\s*\*?([A-Za-z_0-9]+)\s*\(',l)
    if m and not l.rstrip().endswith(';'): funcs.append((i+1,m.group(1)))
def enclosing(line):
    best=None
    for ln,n in funcs:
        if ln<=line: best=(ln,n)
        else: break
    return best
handler_line={n:ln for ln,n in funcs}
# official names from comments
cn={}
for l in open(G+'/cnames.txt'):
    op,name,ln=l.rstrip('\n').split('\t'); cn.setdefault(op,(name,int(ln)))
# struct header defs locations
defloc={}
for fn in ['src/map/packets.hpp','src/map/packets_struct.hpp']:
    for i,l in enumerate(open(R+'/'+fn,encoding='latin-1')):
        m=re.search(r'DEFINE_PACKET_HEADER\(\s*([A-Za-z0-9_]+)\s*,',l)
        if m: defloc.setdefault(m.group(1),'%s:%d'%(fn,i+1))
        m=re.search(r'^\s*([a-zA-Z_0-9]+Type)\s*=\s*0x',l)
        if m: defloc.setdefault(m.group(1),'%s:%d'%(fn,i+1))
# usage of HEADER_X in clif.cpp
use={}
for i,l in enumerate(clif):
    for m in re.finditer(r'HEADER_([A-Z0-9_]+)|\b([a-z][a-zA-Z_0-9]*Type)\b',l):
        k=m.group(1) or m.group(2)
        if k not in use:
            e=enclosing(i+1)
            if e and e[1]!='packetdb_addpacket' and not e[1].startswith('packetdb'): use[k]=(i+1,e[1],e[0])
sizes={}
for l in open(G+'/sizes.txt'):
    n,op,sz,var=l.rstrip('\n').split('\t'); sizes[n]=(int(op,16),sz,var)
enumt={}
for l in open(G+'/enumtypes.txt'):
    n,v=l.strip().split(' = '); enumt[n]=int(v,16)
seq=[]
for l in open(G+'/seq.txt'):
    op,ln,h,sym,src=l.rstrip('\n').split('\t'); seq.append((int(op,16),int(ln),h,sym,src))
final={}
for i,(op,ln,h,sym,src) in enumerate(seq): final[op]=(op,ln,h,sym,src,i)
eff=[(v[0],v[1],v[2],v[3]) for v in final.values()]
effd={e[0]:e for e in eff}
srcof={op:v[4] for op,v in final.items()}
# preferred opcode per handler = most recently assigned surviving opcode
pref={}
for op,v in final.items():
    h=v[2]
    if not h: continue
    if h not in pref or v[5]>final[pref[h]][5]: pref[h]=op
GENERIC={'clif_parse_dull','clif_parse_debug'}
def is_pref(op,h): return h in GENERIC or pref.get(h)==op
# names from comments right above the handler
def hnames(h):
    L=handler_line.get(h)
    if not L: return []
    out=[]
    for l in clif[max(0,L-40):L-1]:
        m=re.match(r'^///? ?([0-9a-fA-F]{4}) .*\(([A-Z][A-Z0-9_]+)\)',l)
        if m: out.append((int(m.group(1),16),m.group(2)))
        if re.match(r'^(void|static|int32|bool)',l): out=[]
    return out
def hname(op,h):
    ns=hnames(h)
    for o,n in ns:
        if o==op: return n
    return ns[-1][1] if ns else ''
CATS=[('GM/Admin',r'clif_parse_GM|clif_parse_gm_|GMKick|GMHide|GMShift|GMRecall|GMRc|GMRemove|GMFullStrip|GMChangeMapType|clif_parse_Check\b|ADMIN|_GM_'),
('Conexão/Sessão',r'WantToConnection|LoadEndAck|TickSend|QuitGame|Restart|PING|HowMany|ACCEPT_ENTER\b|REFUSE_ENTER\b|NOTIFY_TIME|NOTIFY_BAN|RESTART_ACK|ACK_REQ_DISCONNECT|dull|debug|ReqDisconnect|_AID\b|MAPPROPERTY|MAP_PROPERTY|ZONE|SERVERMOVE'),
('Armazém/Correio/Banco/Leilão',r'Storage|STORAGE|storage|Kafra|Mail|MAIL|mail|Auction|AUCTION|Bank|BANK|BANKING|bank|Rodex'),
('Grupo/Guilda/Social/Troca',r'Party|PARTY|party|Guild|GUILD|guild|Friend|FRIEND|friend|Clan|CLAN|clan|Adopt|ADOPT|Marr|Battle|BATTLE|bg_|BG_|Bg|Booking|BOOKING|Emblem|EMBLEM|Trade|TRADE|Exchange|EXCHANGE|Duel|Ranking|RANKING|rank|Couple|COUPLE|Baby|BABY'),
('Chat/Mensagens',r'Message|Wis|Broadcast|ChatAdd|ChatLeave|ChatRoom|CreateChat|Chat|CHAT|MSG|WHISPER|BROADCAST|PMIgnore|Emotion|EMOTION|TALK|Ignore|Channel|CHANNEL|Talkie|DisplayMessage'),
('NPC/Loja/Script',r'sale_|roulette|barter|stylist|captcha|macro_|Npc|NPC|npc|Shop|SHOP|Buy|BUY|Sell|SELL|Cash|CASH|cash|Market|MARKET|Barter|BARTER|Vending|VENDING|vending|Buying|BUYING|SearchStore|SSILIST|Store|STORE|Roulette|ROULETTE|Captcha|CAPTCHA|Macro|MACRO|Dialog|DIALOG|Progress|PROGRESS|DEALTYPE|Dealtype|Selldeal|Purchase|PURCHASE'),
('Combate/Skills/Homun/Merc',r'Skill|SKILL|Action|ACTION|ATTACK|DAMAGE|Autospell|AUTOSPELL|Hom|HOM|Merc|MER_|MERSOL|Elemental|ELEMENTAL|Cast|CAST|Devotion|DEVOTION|Spirits|SPIRITS|Combo|COMBO|Warp|WARP|Pos\b'),
('Itens/Inventário/Equip/Cart',r'refine|laphine|enchant|RemoveOption|Cooking|SelectEgg|changedress|Item|ITEM|Equip|EQUIP|Inventory|INVENTORY|inventory|Cart|CART|cart|Card|CARD|Refine|REFINE|Repair|REPAIR|Arrow|ARROW|Weapon|WEAPON|Enchant|ENCHANT|Upgrade|UPGRADE|Reform|REFORM|Laphine|LAPHINE|Look|LOOK|Sprite|SPRITE|equip|item|UseItem|Produce|PRODUCE|Make|MAKE|Pharmacy|Identify|IDENTIFY|Compound|COMPOUND'),
('Status/Personagem/Quest/Pet',r'Status|STATUS|status|Stat|STAT|PAR_CHANGE|LONGPAR|Exp|EXP|exp|Job|JOB|Hat|HAT|Title|TITLE|Achievement|ACHIEVEMENT|achievement|Quest|QUEST|quest|Pet|PET|pet|Hotkey|HOTKEY|hotkey|SHORTCUT|Config|CONFIG|Attendance|ATTENDANCE|Effect|EFFECT|Name|NAME|CharName|Hp|HP|Sp\b|SP\b|Font|FONT|Style|STYLE|Cloth|CLOTH|Hair|HAIR|Ranking'),
('Movimento/Unidades no mapa',r'unit|spawn|idle|walking|camerainfo|Walk|Move|MapMove|ChangeDir|MOVE|MAPMOVE|DIR|STOPMOVE|Navi|NAVI|SpawnUnit|VANISH|APPEAR|STANDENTRY|NEWENTRY|IDLE|UNIT|Unit|Position|POSITION|Spawn|SPAWN|Blown|Slide|SLIDE|HIGHJUMP')]
DISPLAY=['Conexão/Sessão','GM/Admin','Movimento/Unidades no mapa','Chat/Mensagens','Status/Personagem/Quest/Pet','Itens/Inventário/Equip/Cart','Combate/Skills/Homun/Merc','NPC/Loja/Script','Grupo/Guilda/Social/Troca','Armazém/Correio/Banco/Leilão','Outros']
def cat(s):
    for c,rx in CATS:
        if re.search(rx,s): return c
    return 'Outros'
def nm(op):
    v=cn.get('%04x'%op); return v
os.makedirs(OUT,exist_ok=True)
# ---------- CZ (client->map) ----------
czall=[e for e in eff if e[2]]
cz=[e for e in czall if is_pref(e[0],e[2])]
legacy=[e for e in czall if not is_pref(e[0],e[2])]
rows=collections.defaultdict(list)
for op,ln,h,sym in cz:
    oname=sym.replace('HEADER_','') if sym.startswith('HEADER_') else hname(op,h)
    rows[cat(h+' '+oname)].append((op,ln,h,oname,sym))
with open(OUT+'/03-map-cliente-para-servidor.md','w') as f:
    f.write('# Map server: pacotes Cliente → Servidor (CZ)\n\n')
    f.write('> Gerado por `docs/client-map/tools/gen_map_catalog.sh` a partir de `src/map/clif_packetdb.hpp` + `src/map/clif_shuffle.hpp` com **PACKETVER=%s** (valor padrão em `src/config/packets.hpp:16`).\n' % PV)
    f.write('> Regra do rAthena: a **última** definição de um opcode vence (`packetdb_addpacket`, `src/map/clif.cpp:25806`).\n')
    f.write('> `Tam` = tamanho fixo em bytes; `-1` = tamanho variável (bytes 2..3 = comprimento total).\n')
    f.write('> `Handler` aponta para a função que processa o pacote em `src/map/clif.cpp` (número da linha).\n\n')
    f.write('Opcodes **preferidos** (os que um cliente desta versão usa): **%d**. Além deles o servidor ainda aceita **%d** aliases herdados de versões antigas (lista no final; não use no Unity).\n\n' % (len(cz),len(legacy)))
    f.write('| Categoria | Qtde |\n|---|---|\n')
    for c in DISPLAY:
        if rows[c]: f.write('| %s | %d |\n'%(c,len(rows[c])))
    f.write('\n')
    for c in DISPLAY:
        if not rows[c]: continue
        f.write('## %s\n\n| Opcode | Tam | Nome | Handler (clif.cpp:linha) | Definido em | Status Unity |\n|---|---|---|---|---|---|\n'%c)
        for op,ln,h,oname,sym in sorted(rows[c]):
            hl=handler_line.get(h)
            f.write('| `0x%04X` | %s | %s | `%s`%s | `%s` | ☐ |\n'%(op,ln,oname or '—',h,(' :%d'%hl) if hl else '',srcof[op]))
        f.write('\n')
    f.write('## Aliases legados (o servidor aceita, mas o cliente 2021 não usa)\n\nSão opcodes antigos que ficaram mapeados para algum handler porque o `clif_packetdb.hpp` é cumulativo. **Não implemente** estes no Unity; use o opcode preferido do mesmo handler acima. A classificação é automática (o opcode atribuído por último a um handler é o preferido); se um alias parecer necessário, confira o `#if PACKETVER` na linha indicada em \"Definido em\".\n\n| Opcode | Tam | Handler | Preferido | Definido em |\n|---|---|---|---|---|\n')
    for op,ln,h,sym in sorted(legacy):
        f.write('| `0x%04X` | %d | `%s` | `0x%04X` | `%s` |\n'%(op,ln,h,pref[h],srcof[op]))
# ---------- ZC (map->client) ----------
zc=[]
seen=set()
for n,(op,sz,var) in sizes.items():
    if n.startswith('CZ_'): continue
    zc.append((op,n,sz,var,'struct'))
    seen.add(op)
for n,op in enumt.items():
    if op in seen: continue
    if n in use or True:
        e=effd.get(op); zc.append((op,n,str(e[1]) if e else '?', '1' if (e and e[1]==-1) else '0','enum')); seen.add(op)
# packetdb-only (no handler) entries not covered
extra=[]
for op,ln,h,sym in eff:
    if h or op in seen: continue
    off=nm(op)
    if off and off[0].startswith(('CZ_','CA_','CH_')): continue
    extra.append((op,ln,off))
zrows=collections.defaultdict(list)
for op,n,sz,var,kind in zc:
    zrows[cat(n)].append((op,n,sz,var,kind))
with open(OUT+'/04-map-servidor-para-cliente.md','w') as f:
    f.write('# Map server: pacotes Servidor → Cliente (ZC)\n\n')
    f.write('> Gerado por `docs/client-map/tools/gen_map_catalog.sh` com **PACKETVER=%s** a partir das structs em `src/map/packets.hpp` e `src/map/packets_struct.hpp` (tamanhos calculados pelo compilador com `sizeof`).\n' % PV)
    f.write('> `Var` = 1 quando o pacote tem `packetLength` (tamanho variável; o valor da coluna Tam é o cabeçalho mínimo).\n')
    f.write('> `Enviado por` = primeira função em `src/map/clif.cpp` que monta o pacote (linha). Abra essa função para ver o significado de cada campo.\n\n')
    f.write('Total de pacotes ZC com struct/enum nesta versão: **%d**. Mais **%d** opcodes que só têm tamanho na packetdb (ver final): parte é montada à mão com WFIFO* e parte é de versões antigas que o servidor não envia mais a um cliente 2021.\n\n'%(len(zc),len(extra)))
    f.write('| Categoria | Qtde |\n|---|---|\n')
    for c in DISPLAY:
        if zrows[c]: f.write('| %s | %d |\n'%(c,len(zrows[c])))
    f.write('\n')
    for c in DISPLAY:
        if not zrows[c]: continue
        f.write('## %s\n\n| Opcode | Nome | Tam | Var | Definição | Enviado por | Status Unity |\n|---|---|---|---|---|---|---|\n'%c)
        for op,n,sz,var,kind in sorted(zrows[c]):
            u=use.get(n)
            f.write('| `0x%04X` | %s | %s | %s | `%s` | %s | ☐ |\n'%(op,n,sz,var,defloc.get(n,'?'),('`%s` :%d'%(u[1],u[2])) if u else '—'))
        f.write('\n')
    f.write('## Opcodes só na packetdb (sem struct; montados com WFIFO*/WBUF*)\n\nProcure o opcode em `src/map/clif.cpp` (ex.: `grep -n "0x01d7" src/map/clif.cpp`).\n\n| Opcode | Tam | Nome (comentário em clif.cpp) |\n|---|---|---|\n')
    for op,ln,off in sorted(extra):
        f.write('| `0x%04X` | %d | %s |\n'%(op,ln,('%s (clif.cpp:%d)'%off) if off else '—'))
print(len(cz),len(legacy),len(zc),len(extra))
