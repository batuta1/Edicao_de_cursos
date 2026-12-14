#!/bin/sh
# Aplica em cadeia os roteiros de <curso>/edu-<curso>-blocos/trabalho/roteiros (ordem alfabetica) e grava curso_v1.json.
# Uso: sh aplicar_roteiros.sh essentials|hands-on
set -e
set -o pipefail
P=$(cat prefixo.txt)
S="/c/Users/João V/.claude/skills/inserir-blocos-scorm"
T="$1/$P-$1-blocos/trabalho"
rm -rf "$T/etapas"; mkdir -p "$T/etapas"
ant="$T/curso_original.json"; n=0
for r in "$T"/roteiros/*.json; do
  n=$((n+1)); saida="$T/etapas/$(printf %02d $n).json"
  python -X utf8 "$S/scripts/inserir_sequencia.py" "$ant" --roteiro "$r" --modelos "$S/modelos/" --saida "$saida" | tail -1
  ant="$saida"
done
cp "$ant" "$T/curso_v1.json"
python -X utf8 "$S/scripts/validar.py" "$T/curso_v1.json" --original "$T/curso_original.json" --modelos "$S/modelos/" | tail -12
