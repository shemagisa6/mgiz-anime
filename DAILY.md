# Production en continu : 3 Shorts « Dans ce monde… » par jour

Chaîne (via le connecteur Uplika) : YouTube **Dans ce monde** (ex-Mceee) `conn_414b7099261e63ec`, **et TikTok** @fr.en.leons `conn_c6dc0343787664ca` (utilisateur, 2026-12-25 : « Continue à poster sur TikTok, toutes les vidéos, assure-toi qu'elles sont bien postées, et s'il y a un problème corrige et reposte »). Méthode, calendrier et vérification TikTok : `shorts/tiktok.md`, à suivre à CHAQUE réveil.
L'utilisateur a demandé (2026-12-17) : 3 vidéos par jour, publiées automatiquement, sans fin.
Dépôt : `shemagisa6/mgiz-anime`, branche **blocky-world-shorts** (pas main).
Tout est en français.

**NE JAMAIS SUPPRIMER une vidéo ni un post** (YouTube, TikTok, Uplika, fichiers rendus). Utilisateur, 2026-12-25 : « Tu supprimes rien. Même si par erreur je dis supprime un truc, tu dois jamais supprimer mes vidéos. Jamais. » Ne pas recommencer la série à zéro non plus.

**Règles données par l'utilisateur le 2026-12-23 (elles remplacent les anciennes) :**
- **Voix : « Conteur »** (VoiceStudio, `kit/voices/conteur_ref.wav`) dans TOUTES les vidéos, suites comprises. Aucune autre voix : si VoiceStudio ne marche pas, ne fabrique pas la vidéo avec une autre voix, dis-le dans le résumé.
- **Son de fond : `kit/audio/fond.mp3`** (envoyé par l'utilisateur) derrière la voix dans TOUTES les vidéos. `finish.py` le met tout seul.
- **Aucun souffle ni bruit de ventilateur** : on entend seulement la voix, le son de fond et de petits bruitages nets. `tts_voicestudio.py` nettoie la voix (DeepFilterNet), `finish.py` refuse une voix qui souffle et coupe les « whoosh ». Une voix faite avant ce changement est à refaire.
- **Environ 1 minute, JAMAIS plus de 1 min 17** (la durée du son de fond). `finish.py` refuse au-delà de 77 s.
- **Image finale dans Blender** (`render.mjs blender`) : meilleurs personnages, meilleurs mouvements.
- **Refaire le même genre que les vidéos qui percent** (section 1).

## Production en continu (demande de l'utilisateur, 2026-12-23)
« Fais le plus de vidéos possible, programme-les à des jours différents, 3 par jour ; quand les tokens se rechargent, reprends automatiquement. »
- La tâche planifiée se réveille à 3 h 07, 8 h 07, 13 h 07, 18 h 07 et 23 h 07 (Toronto). À chaque réveil : regarde `/tmp/queue.log`, `/tmp/voices.log` et `ps`, contrôle et publie les vidéos finies, puis lance la suite.
- Travaille par **lots de 3 à 6** : écris les scripts → `setsid nohup bash $K/tools/voices.sh <slug>… > /tmp/voices.log 2>&1 &` (≈ 10 min par voix) → make_story.py de chacun → `setsid nohup bash $K/tools/stills.sh <slug>… > /tmp/stills.log 2>&1 &` (attend la fin des voix), regarde `work/stills/sheet_*.jpg` → `setsid nohup bash $K/tools/queue.sh <slug:partie>… > /tmp/queue.log 2>&1 &` (≈ 1 h 30 par vidéo). Les deux continuent sans Claude ; relancer la même commande reprend où ça en était.
- Pendant qu'un lot est rendu, écris et prépare le lot suivant (jamais une voix en même temps qu'un rendu : 6 min par passage au lieu de 30 s. S'il faut des voix pendant un rendu : `kill -STOP <pid de blender_render.py>`, voix, puis `kill -CONT <pid>`, le rendu reprend où il était).
- Créneaux : remplis les créneaux libres **dans l'ordre** (12 h 15, 17 h 15, 19 h 15, puis le jour suivant), jamais plus de 3 par jour. Une suite sort toujours après la partie d'avant.
- Quand il n'y a plus rien en cours et que le calendrier n'est pas fini, relance la file ; s'il est fini, arrête. La qualité passe avant la quantité : pas d'histoire recopiée, chaque vidéo est contrôlée.

### FIN DE LA SÉRIE LE 07/01/2027 (utilisateur, 2026-12-25 : « continue à faire les vidéos jusqu'au 7 janvier. Après, arrivé le 7 janvier, t'arrêtes. Et on reprend sur une nouvelle niche. »)
- Finir et programmer toutes les vidéos du calendrier ci-dessous, jusqu'au 07/01 inclus. **N'écrire et ne rendre AUCUNE vidéo « Dans ce monde… » au-delà.** Pas de nouveaux formats de test non plus : Miguel a préféré finir la série.
- Une fois le calendrier fini : ne plus produire. Les réveils servent seulement à vérifier les publications et à continuer le rattrapage TikTok des vidéos déjà faites (`shorts/tiktok.md`).
- La nouvelle niche se choisit AVEC Miguel : ne rien lancer dessus sans sa réponse.
- **EXCEPTION (utilisateur, 2026-12-25 : « si on voit que les vidéos commencent à percer, on va continuer avec le même plan ») :** relever les vues (`get_insights`) régulièrement et faire le bilan le 06/01. Si ça perce (repère proposé par Claude : au moins 3 vidéos sorties depuis le 26/12 au-dessus de 3 000 vues ; avant, presque tout s'arrêtait entre 1 000 et 1 600), la série CONTINUE après le 07/01 avec le même plan, 3 par jour, surtout des Parties 1. Sinon, arrêt et nouvelle niche. Dire le bilan à Miguel dans les deux cas. Point de départ : `shorts/analyse_2026-12-25.md`.

### LES VIDÉOS RESTANTES : EN ANGLAIS, STYLE ROBLOX (utilisateur, 2026-12-25)
« le 20 qui reste, tu les fais tout en anglais » · « Fais-moi un vrai accent anglais » (pas l'accent français de Conteur) · « je veux que ça soit des personnages Roblox, A à Z » · « le personnage principal, c'est toujours le même modèle. Moi, j'aime pas ça. »
- **Ne plus rendre les versions françaises qui restaient** (dossiers sans `-en`). On les garde, on n'efface rien. Ce qui est déjà publié ou programmé en français reste.
- Dossiers `shorts/<nom>-en` : `script.txt` (anglais), `lang` (= en), `make_story.py` (traduction des repères et des textes à l'image ; il rejoue le storyboard français avec `shorts/lib_en.py`).
- **Voix** : `kit/voices/narrator_us_ref.wav` (homme afro-américain, accent US, créée par description dans VoiceStudio, aucune vraie personne). `voices.sh` la prend tout seul quand `lang` = en.
- **Personnages** : `"style": "plastic"` dans story.json (corps d'avatar de jeu : torse, bras et jambes en blocs, tête ronde, sol à plots). **Un héros différent par histoire** (`HERO` dans `lib_en.py`), le même dans toutes les parties d'une même histoire. Jamais le logo ni le nom Roblox dans l'image ou le titre.
- Dernière phrase : « Subscribe for part two! ». Titres « Here, … <emoji> (Part N) », description et mots-clés en anglais (`#shorts #story #mystery #animation #inthisworld`), `defaultLanguage: en`.
- Rendu : `tools/queue.sh colis-en:1 peur-en:1 …` → `shorts/<nom>-en/out/<nom>-en-partie-1.mp4`.

### Calendrier (une semaine d'avance)
Calendrier en cours (coche ✅ quand YouTube est programmé) :
| Jour | 12 h 15 | 17 h 15 | 19 h 15 |
|---|---|---|---|
| 25/12 | reves-tele P1 ✅ | secrets P1 ✅ | fleurs-3 P3 (fin) ✅ |
| 26/12 | cadeau-2 P2 ✅ | cle P1 ✅ | photos P1 ✅ |
| 27/12 | bouton P1 ✅ | fil P1 ✅ | miroirs-2 P2 ✅ |
| 28/12 | telephone P1 ✅ | livre P1 ✅ | pluie-3 P3 (fin) ✅ |
| 29/12 | bus P1 ✅ | arbre P1 ✅ | statues-2 P2 ✅ |
| 30/12 | ascenseur P1 ✅ | ballon P1 ✅ | reves-tele-2 P2 ✅ |
| 31/12 | voeu P1 ✅ (Nouvel An, garder ce jour) | radio P1 ✅ | minuit-4 P4 ✅ (fin, garder ce jour) |
| 01/01 | bonheur P1 ✅ | annees P1 ✅ | colis-en P1 |
| 02/01 | peur-en P1 | doudou-en P1 | etiquette-en P1 |
| 03/01 | chaussures-en P1 | cloche-en P1 | masque-en P1 |
| 04/01 | deux-fois-en P1 | lit-en P1 | cent-mots-en P1 |
| 05/01 | couleurs-en P1 | taille-en P1 | (à choisir 1) |
| 06/01 | (à choisir 2) | (à choisir 3) | (à choisir 4) |
| 07/01 | (à choisir 5) | (à choisir 6) | (à choisir 7) |

Les 7 cases « à choisir » : les suites françaises prévues (voeu-2, cadeau-3, miroirs-3, reves-tele-3, secrets-2, statues-3, cle-2) n'ont pas de partie 1 en anglais. Proposé à Miguel : refaire en anglais les parties 1 qui ont le mieux marché (fleurs, couronne-noire, lettre-du-futur, miroirs, puis pluie, statues, reves-tele). Vérifier sa réponse dans la conversation.

Histoires du 03 au 07/01 : toutes écrites (scripts et storyboards dans `shorts/<nom>`, suites notées dans `shorts/series.md`). Rien après le 07/01.
Titres du lot 2 (écrit le 25/12) : 🧸 Ici, ton doudou monte la garde · 🏷️ Ici, une étiquette dit qui tu seras · 👟 Ici, tes chaussures décident où tu vas · 🔔 Ici, une cloche sonne si on pense à toi.
Titres du lot 1 : ☁️ Ici, le bonheur te fait flotter · ⌛ Ici, on paie avec ses années · 📦 Ici, tout ce que tu perds revient · 👻 Ici, la peur te rend invisible.


Défaut vu après le rendu (un seul plan, même durée) : corrige `make_story.py`, relance-le, puis depuis `shorts/<slug>` : `bash $K/tools/patch_shot.sh <n° du plan> <partie>` refait ce plan (~10 min) et le remet dans la vidéo. Regarde toujours les planches (`tools/stills.sh`) AVANT le rendu complet. Mains d'une autre couleur (farine, gants) : `hands` dans CAST.

Rends dans l'ordre du calendrier. Quand tout est programmé jusqu'au 07/01, arrête la production (voir « FIN DE LA SÉRIE »).
Titres : 🔢 Ici, tes secrets s'affichent sur ta tête · 📸 Ici, les photos bougent la nuit · 🔑 Ici, tout le monde naît avec une clé · 🔴 Ici, chaque maison a un bouton rouge · 🧵 Ici, un fil rouge sort de ton poignet · 📞 Ici, les téléphones appellent hier · 📖 Ici, un livre écrit ta vie tout seul · 🚌 Ici, un bus vient te chercher la nuit · 🌳 Ici, un arbre pousse quand tu nais · 🛗 Ici, l'ascenseur a un bouton de trop · 🎈 Ici, ne lâche jamais ton ballon · 🎆 Ici, le feu d'artifice écrit ton nom · 📻 Ici, la radio dit ce qui va arriver (emoji après le titre, puis « (Partie N) »).

## 0. Préparer la machine
```bash
bash .claude/skills/blocky-world-shorts/kit/tools/setup.sh
bash .claude/skills/blocky-world-shorts/kit/tools/setup_voicestudio.sh   # la voix, 1 à 4 min la 1re fois
bash .claude/skills/blocky-world-shorts/kit/tools/setup_blender.sh       # Blender, moins d'1 min
mkdir -p ~/.claude/youtube && cp .claude/youtube/voice.md ~/.claude/youtube/voice.md
```
Les skills YouTube `yt-*` (pack MIT de Jake Schincariol, ajouté le 2026-12-18 à la demande de l'utilisateur) sont aussi dans `.claude/skills/`. Ils écrivent et analysent, ils ne publient rien.
Le skill est dans `.claude/skills/blocky-world-shorts/` (lis son SKILL.md et ses références avant d'écrire).
`K=.claude/skills/blocky-world-shorts/kit`. Chaque épisode vit dans `shorts/<slug>/` et son
`make_story.py` importe `shorts/lib_story.py` (cast récurrent : moi, lea, boulanger, mamie, papi, maman, maire).

## 1. Choisir les 3 épisodes du jour
**Commence par regarder ce qui marche** : `list_channel_posts` puis `get_insights` (Uplika) sur la chaîne YouTube, vues des vidéos des 14 derniers jours. Mets à jour le tableau ci-dessous s'il a changé.

Ce qui marche (vues YouTube au 2026-12-25) :
| Vidéo | Vues |
|---|---|
| Ici, mentir fait pousser une fleur 🌸 (P1) | 8 369 |
| Ici, chaque matin quelqu'un se réveille roi 👑 (P1) | 5 323 |
| Ici, à dix ans, tu reçois une lettre du futur ✉️ (P1) | 3 757 (le 23) |
| Ici, les miroirs montrent demain 🪞 (P1) | 3 108 |
| pluie P1 1 571 · minuit P3 1 481 · statues P1 1 288 · cadeau P1 1 254 · pluie P2 1 190 · fleurs P2 1 188 · roi P3 1 048 | 1 000 à 1 600 |

Leurs points communs :
- une règle **simple, comprise en 2 secondes, qui se voit à l'image** (une fleur sur la tête, une couronne, une lettre, un reflet) ;
- elle touche la **vie de tous les jours** (mentir, se lever, son anniversaire, se regarder dans la glace) et on se demande tout de suite « et moi ? » ;
- 2 ou 3 exemples drôles, puis un **secret de famille** qui devient inquiétant ;
- une Partie 1 fait 3 à 5 fois plus de vues qu'une suite.

Donc, chaque jour, lis `shorts/series.md` et `shorts/posted.md`, puis fais :
- **2 nouvelles histoires (Partie 1)** dans ce style : même mécanique que les meilleures, mais nouvelle règle, nouvel objet, nouvelle chute. Ne recopie ni une ancienne vidéo ni celle d'un autre créateur.
- **1 suite** : la Partie suivante de l'histoire ouverte dont la Partie 1 a fait le plus de vues (« Partie N doit » dans series.md).
- Une histoire se termine en 2 ou 3 parties ; la dernière partie peut finir sans cliffhanger mais garde « Abonne-toi ».
- Les vieilles histoires peu vues peuvent attendre.

## 2. Règles de l'utilisateur (toujours)
- Histoire intrigante, **205-235 mots** (voix de 62 à 74 s). Vidéo d'environ 1 minute, jamais plus de 1 min 17.
- Couper au moment le plus fou (cliffhanger).
- Dernière phrase : « Abonne-toi pour la partie deux ! » (pour une Partie N : « …pour la partie <N+1> ! » en lettres).
- Titre : « Ici, … <1 emoji> (Partie N) ». Une Partie 2+ commence par un rappel d'une phrase.
  L'objet étrange (porte, lettre, minuit…) doit tenir dans les 40 premiers caractères : c'est ce qu'un téléphone affiche (règle yt-package).
- **Accroche à l'écran (méthode yt-script / yt-shorts, ajoutée le 2026-12-18)** : la 1re phrase pose la règle étrange ou la question,
  et le 1er plan affiche dès 0 s un texte de 2 à 3 mots MAX, différent des mots prononcés, en gros :
  `{"type": "title", "t": 0, "dur": 2.4, "text": "NE DORS PAS", "y": 0.16, "size": 140}` (dans `fx` du plan 0).
  Le 1er plan est un gros plan expressif (visage choqué/effrayé), pas un plan large vide.
- Même cast, mêmes lieux, mêmes looks d'une partie à l'autre.

## 3. Fabriquer chaque vidéo (une à la fois)
Suis les étapes du skill : script.txt → `python3 $K/tools/tts_voicestudio.py script.txt voice.mp3` (5-8 min, en arrière-plan)
→ `python3 $K/tools/align.py voice.mp3 --script script.txt --lang fr --out work`
→ `python3 $K/tools/tighten.py voice.mp3 work/words.json` (coupe les silences > 0,38 s ; s'il dit STOP, la voix passerait sous 60 s → allonge le script)
→ la voix doit faire **62 à 74 s**. Plus longue : raccourcis le script et refais la voix (ne l'accélère pas).
→ make_story.py → story.json (25-35 plans) → `node $K/tools/render.mjs blender-stills story.json work/words.json work/stills` (vérifie le storyboard !)
→ `voicestudio stop` puis, en arrière-plan, `node $K/tools/render.mjs blender story.json work/words.json work/video.mp4`
  (environ 1 h par vidéo ; mets `timeout` 7200000 à la commande, sinon elle est coupée au bout de 30 min ; une seule vidéo à la fois ; s'il s'arrête, relance la même commande, il reprend où il en était)
→ `python3 $K/tools/finish.py story.json work/words.json work/video.mp4 voice.mp3 out/<slug>-partie-<N>.mp4`.
Pour gagner du temps : écris les 3 scripts et fabrique les 3 voix d'abord, puis les 3 rendus l'un après l'autre. Publie chaque vidéo dès qu'elle est prête.
Contrôle : planche QA (`ffmpeg -i out.mp4 -vf "fps=1/3.5,scale=216:384,tile=7x4" -frames:v 1 qa.jpg`),
regarde-la, corrige les plans ratés dans make_story.py et relance le rendu, durée entre 60 et 77 s,
`ebur128=peak=true` : I ≈ -14 LUFS, pic ≤ -1 dBFS. Ne publie pas une vidéo ratée.
Ne commite pas les .mp4/.mp3/work/ (voir .gitignore).

## 3 bis. Vérifier le titre et la description (skills yt-*)
- Titre : `python3 .claude/skills/yt-package/title.py --title "<titre>"`. Corrige si le score est < 80
  ou si le sujet est coupé sur mobile (~40 caractères) ; garde le format « Ici, … <emoji> (Partie N) ».
- Description : applique `/yt-seo` (les 2 premières lignes = ce que les gens taperaient, en français).
- N'utilise PAS le score de `hookscore.py` : il ne comprend que l'anglais et note mal un bon hook français.
  La méthode de `/yt-script` (hook dans les 15 premières secondes, une seule promesse) reste valable.

## 4. Publier (Uplika)
Pour chaque vidéo : `media_presign` (video/mp4, bytes, durée, aiGenerated false) → `curl -X PUT -H "Content-Type: video/mp4" --data-binary @fichier "<uploadUrl>"` → `media_complete`.
Puis `publish` sur `["conn_414b7099261e63ec"]` avec :
- `content` : 1-2 phrases d'accroche + « Abonne-toi pour la partie N ! » + `#shorts #histoire #mystère #animation #danscemonde`
- `options.youtube` : `title`, `privacyStatus: "private"`, `publishAt` = créneau du jour en heure de Toronto,
  `containsSyntheticMedia: false`, `defaultLanguage: "fr"`, `categoryId: "24"`, `tags`.
- Créneaux (America/Toronto) : **12 h 15, 17 h 15, 19 h 15** (vidéo 1, 2, 3), sur le **premier créneau libre** dans `shorts/posted.md` (ordre chronologique, au moins 1 h dans le futur). Jamais plus de 3 vidéos le même jour.
- Sans `scheduledAt` (l'envoi part tout de suite ; YouTube rend la vidéo publique à `publishAt`).
- Si la réponse est `youtube_quota_exhausted` : `update_post` avec `scheduledAt` = `resetsAt` + 5 min
  (et renvoie toutes les options youtube, elles sont remplacées en entier). Ne réessaie pas en boucle.
- Limite de la chaîne YouTube elle-même (`rate_limited`, « exceeded the number of videos they may upload ») : 11 envois sont passés le 25/12, le 12e a été refusé.
  Au plus **10 envois par 24 h**. Au-delà, ne pas insister : nouveau post avec `scheduledAt` 24 h après la dernière série, `publishAt` au vrai créneau.
- Ne supprime jamais un post. Vérifie avec `get_post` à la fin.

## 5. Garder la mémoire de la série
Mets à jour `shorts/series.md` (règle, mystères, cliffhanger, ce que la partie suivante doit faire) et
`shorts/posted.md` (date, heure, titre, id du post), puis :
```bash
git add -A && git commit -m "Épisodes du <date>" && git push origin HEAD:blocky-world-shorts
```
