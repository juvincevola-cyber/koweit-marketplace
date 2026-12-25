#!/bin/bash
# usage: rendre.sh <dossier_sortie>  (python avec bpy dans le PATH)
D=$(dirname "$0"); O=$1; W=${W:-576}
python $D/amina.py   w=$W spp=22 n=50 screen=$D/ecran_amina.png out=$O/amina
python $D/flacons.py w=$W spp=20 n=132 even_until=50 out=$O/flacons
python $D/flacons.py w=$W spp=24 n=26 mode=vide out=$O/vide
python $D/tresses.py w=$W spp=24 n=48 out=$O/tresses
