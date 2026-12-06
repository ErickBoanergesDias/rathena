#!/usr/bin/env bash
# Regenera os catálogos do map-server (packets/31-*.md e packets/32-*.md) para um PACKETVER.
# Uso (na raiz do repositório):  docs/client-map/tools/gen_map_catalog.sh [PACKETVER]
# Requer: g++ >= 11 (C++20) e python3. Não precisa compilar o servidor.
set -euo pipefail
PV="${1:-20211103}"
R="$(cd "$(dirname "$0")/../../.." && pwd)"
G="$(mktemp -d)"
INC="-I$R/src -I$R/3rdparty/rapidyaml/src -I$R/3rdparty/rapidyaml/ext/c4core/src -I$R/3rdparty/yaml-cpp/include -I$R/3rdparty/libconfig -I$R/3rdparty/json/include -I$R/3rdparty/httplib -I$R/3rdparty/pcre/include -I$R/3rdparty/mysql/include"
cd "$G"

# 1) Sequência de packetdb (clif_packetdb.hpp + clif_shuffle.hpp) na ordem em que o servidor carrega
sed -e 's/^\s*#define packet(cmd,length).*/#define packet(cmd,length) dump(cmd,length,"",#cmd,__FILE__,__LINE__)/' \
    -e 's/^\s*#define parseable_packet(cmd,length,func,...).*/#define parseable_packet(cmd,length,func,...) dump(cmd,length,#func,#cmd,__FILE__,__LINE__)/' \
    "$R/src/map/clif_packetdb.hpp" > pdb.hpp
cat > gen.cpp <<'CPP'
#include <cstdio>
#include <cstring>
#include "map/clif.hpp"
#include "map/packets.hpp"
#include "map/packets_struct.hpp"
static void dump(int cmd,long len,const char* f,const char* sym,const char* file,int line){ const char*b=strrchr(file,'/'); printf("0x%04x\t%ld\t%s\t%s\t%s:%d\n",cmd&0xffff,len,f,sym,b?b+1:file,line); }
int main(){
#include "pdb.hpp"
#undef packet
#undef parseable_packet
#define packet(cmd,length) dump(cmd,length,"",#cmd,__FILE__,__LINE__)
#define parseable_packet(cmd,length,func,...) dump(cmd,length,#func,#cmd,__FILE__,__LINE__)
#include "map/clif_shuffle.hpp"
return 0;}
CPP
g++ -std=c++17 -w $INC -DPACKETVER="$PV" gen.cpp -o gen
./gen | sed 's/pdb.hpp:/clif_packetdb.hpp:/' > seq.txt

# 2) Headers/structs efetivos e tamanhos (sizeof) das structs do map-server
printf '#include "map/clif.hpp"\n#include "map/packets.hpp"\n#include "map/packets_struct.hpp"\n' > hdr.cpp
g++ -std=c++17 -w $INC -DPACKETVER="$PV" -E -P hdr.cpp > hdr.i
grep -oE "const int16 HEADER_[A-Za-z0-9_]+ = [0-9a-fA-Fx]+" hdr.i | awk '{print $3}' > headers.txt
tr -d '\n' < hdr.i | grep -oE "struct PACKET_[A-Za-z0-9_]+ ?\{" | sed -E 's/struct (PACKET_[A-Za-z0-9_]+).*/\1/' | sort -u > structs.txt
grep -oE "\b[a-zA-Z_0-9]+Type = 0x[0-9a-fA-F]+" hdr.i | sort -u > enumtypes.txt
{ echo '#include <cstdio>'; echo '#include "map/clif.hpp"'; echo '#include "map/packets.hpp"'; echo '#include "map/packets_struct.hpp"'
  echo 'template<class T> constexpr bool isvar(){ if constexpr (requires (T t){ t.packetLength; }) return true; else return false; }'
  echo 'int main(){'
  while read -r n; do b=${n#HEADER_}
    if grep -qx "PACKET_$b" structs.txt; then echo "printf(\"%s\t0x%04x\t%zu\t%d\n\",\"$b\",(unsigned)(uint16)$n,sizeof(PACKET_$b),(int)isvar<PACKET_$b>());"
    else echo "printf(\"%s\t0x%04x\t?\t?\n\",\"$b\",(unsigned)(uint16)$n);"; fi
  done < headers.txt
  echo 'return 0;}'; } > sizes.cpp
g++ -std=c++20 -w $INC -DPACKETVER="$PV" sizes.cpp -o sizes
./sizes > sizes.txt

# 3) Nomes oficiais vindos dos comentários "/// XXXX ... (NOME)" em clif.cpp
grep -noE "^///? ?[0-9a-fA-F]{4} .*\(([A-Z][A-Z0-9_]+)\)" "$R/src/map/clif.cpp" \
 | sed -E 's/^([0-9]+):\/\/\/? ?([0-9a-fA-F]{4}) .*\(([A-Z][A-Z0-9_]+)\)$/\2\t\3\t\1/' \
 | awk -F'\t' '{print tolower($1)"\t"$2"\t"$3}' | sort -u -k1,1 > cnames.txt

# 4) Monta os markdowns
PV="$PV" GEN_DIR="$G" REPO="$R" python3 -I "$R/docs/client-map/tools/mkmap.py" "$G/out"
cp "$G/out/03-map-cliente-para-servidor.md" "$R/docs/client-map/packets/31-map-cliente-para-servidor.md"
cp "$G/out/04-map-servidor-para-cliente.md" "$R/docs/client-map/packets/32-map-servidor-para-cliente.md"
echo "OK: catálogos regenerados para PACKETVER=$PV (temp: $G)"
