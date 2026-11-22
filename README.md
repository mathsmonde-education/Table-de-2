# Table de 2 — Vidéo animée style jeu vidéo vintage

Animation 1080x1920 (vertical, 30 fps, ~49 s) : un vaisseau 8-bit tire des lasers
sur les opérations de la table de 2 (2*1 a 2*10). Chaque operation explose et
affiche le bon resultat ; le 2e tir (2*2) est rate (NON !, son d'erreur) puis
reussi au 2e essai. Finale : BRAVO!, coupe doree et feux d'artifice.
Le bandeau **MATHS MONDE** est affiche en permanence.

Couleurs de la chaine : rose #F72585, violet #7209B7, bleu fonce #3A0CA3,
bleu clair #4361EE, turquoise #4CC9F0.

Musique 8-bit a 168 BPM (melodie en Mi mineur, toutes les notes en croches) :
mi . mi si mi fa# sol fa# / mi . do mi mi fa# sol fa# /
re . si re sol sol la fa# / fa# . re fa# sol sol fa#
("." = croche de silence, boucle de 8 mesures)
+ effets : laser, explosions, ding, buzzer d'erreur, fanfare, feux d'artifice.

Générée à partir des sources Python de ce dépôt :
- `font5x7.py` — police pixel 5x7
- `timeline.py` — chronologie partagée (video + audio)
- `audio.py` — musique 8-bit + effets sons (numpy -> WAV)
- `render.py` — rendu des frames + encodage ffmpeg (1080x1920)

Regeneration : `python3 audio.py && python3 render.py` (dependances : pillow, numpy, imageio-ffmpeg)
