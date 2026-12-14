#!/bin/sh
# Refaz do zero as fases A (texto) e B (blocos) de Integridade Acadêmica,
# Essentials e Hands On, a partir dos .zip do Articulate. Uso (nesta pasta): sh refazer.sh
set -e
set -o pipefail
R="/c/Users/João V/.claude/skills/revisar-curso-scorm/scripts"
I="/c/Users/João V/.claude/skills/inserir-blocos-scorm/scripts"
Z="../../03_VERSOES_ANTIGAS/integridade-academica/original-articulate"
P=$(cat prefixo.txt)
python -I -X utf8 mapas_essentials.py | tail -1
python -I -X utf8 mapas_handson.py | tail -1
python -I -X utf8 html/build.py | tail -1
python -I -X utf8 gerar_roteiros.py | tail -1
for c in "essentials IntegridadeEssentials integridade-academica-e-uso-responsavel-da-ia-essentials-scorm12-See2v072" "hands-on IntegridadeHandsOn integridade-academica-e-uso-responsavel-de-ia-hands-on-scorm12-xaZgf1rW"; do
  set -- $c; D=$1/$P-$1-blocos
  mkdir -p $D/original $D/saidas $D/teste $D/trabalho
  rm -rf $1/licoes_extraidas_$2 $1/curso$2_editado* $1/$3-REVISADO.zip $D/original/* $D/saidas/* $D/teste/v1 $D/trabalho/curso_original.json $D/trabalho/curso_v1.json
  python -I separar_licoes.py $1/curso$2.json $1/licoes_extraidas_$2
  python -I -X utf8 aplicar_mapas.py $1/curso$2.json $1/licoes_extraidas_$2 $1/revisao_textos | tail -1
  python -I -X utf8 validar_texto.py $1/curso$2.json $1/licoes_extraidas_$2 | tail -2
  python -X utf8 "$R/scorm_reempacotar.py" $1/curso$2.json $1/licoes_extraidas_$2/ --base64-saida $1/curso$2_editado_base64.txt --json-saida $1/curso$2_editado.json --pacote-original "$Z/$3.zip" --pacote-saida $1/$3-REVISADO.zip | tail -1
  python -X utf8 "$I/verificar_scorm.py" $1/$3-REVISADO.zip | tail -1
  cp $1/$3-REVISADO.zip $D/original/
  python -X utf8 "$I/extrair.py" $D/original/$3-REVISADO.zip --saida $D/trabalho/curso_original.json | tail -1
  sh aplicar_roteiros.sh $1 | tail -1
  python -X utf8 "$I/empacotar.py" $D/trabalho/curso_v1.json --pacote-original $D/original/$3-REVISADO.zip --pacote-saida $D/saidas/$3-REVISADO-v1.zip | tail -1
  python -X utf8 "$I/verificar_scorm.py" $D/saidas/$3-REVISADO-v1.zip --original $D/original/$3-REVISADO.zip | tail -2
  mkdir -p $D/teste/v1 && (cd $D/teste/v1 && unzip -q ../../saidas/$3-REVISADO-v1.zip)
done
