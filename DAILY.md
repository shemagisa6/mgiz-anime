# Production en continu : 3 Shorts « Dans ce monde… » par jour

Chaînes (via le connecteur Uplika) : YouTube **Dans ce monde** (ex-Mceee) `conn_414b7099261e63ec` **et TikTok** @fr.en.leons `conn_c6dc0343787664ca` (demandé par l'utilisateur le 2026-12-18 : « poster les vidéos aussi sur TikTok »).
L'utilisateur a demandé (2026-12-17) : 3 vidéos par jour, publiées automatiquement, sans fin.
Dépôt : `shemagisa6/mgiz-anime`, branche **blocky-world-shorts** (pas main).
Tout est en français.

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
- Pendant qu'un lot est rendu, écris et prépare le lot suivant (pas de voix en même temps qu'un rendu : elles se ralentissent).
- Créneaux : remplis les créneaux libres **dans l'ordre** (12 h 15, 17 h 15, 19 h 15, puis le jour suivant), jamais plus de 3 par jour. Une suite sort toujours après la partie d'avant.
- Commence par un lot dès qu'il n'y a plus rien en cours. La qualité passe avant la quantité : pas d'histoire recopiée, chaque vidéo est contrôlée.
- Vidéo programmée plus de 2 jours à l'avance : vérifie au réveil suivant que le post TikTok a toujours son média (Uplika garde les fichiers quelques jours) ; sinon renvoie le fichier et mets le post à jour.

### Objectif : toujours une semaine d'avance (utilisateur, 2026-12-23 : « je veux une semaine de videos pas juste 2 jours »)
Calendrier en cours (scripts tous écrits ; coche ✅ quand YouTube ET TikTok sont programmés) :
| Jour | 12 h 15 | 17 h 15 | 19 h 15 |
|---|---|---|---|
| 25/12 | reves-tele P1 ✅ | secrets P1 ✅ | fleurs-3 P3 (fin) ✅ |
| 26/12 | cadeau-2 P2 ✅ | cle P1 ✅ | photos P1 ✅ |
| 27/12 | bouton P1 ✅ | fil P1 | miroirs-2 P2 |
| 28/12 | telephone P1 | livre P1 | pluie-3 P3 (fin) |
| 29/12 | bus P1 | arbre P1 | statues-2 P2 |
| 30/12 | ascenseur P1 | ballon P1 | reves-tele-2 P2 |
| 31/12 | voeu P1 (Nouvel An, garder ce jour) | radio P1 | minuit-4 P4 (fin, garder ce jour) |

À chaque réveil : pour les TikTok programmés à plus de 48 h, vérifier que la vidéo est encore servie (`curl -sI https://cdn.uplika.com/…/med_….mp4` → 200, l'adresse est dans `get_post`). `mediaExpiresAt` = 48 h après l'envoi ; pas confirmé si un post programmé garde son fichier. Sinon : renvoyer le fichier (`shorts/<slug>/out/`) et `update_post` avec le nouveau média.

Défaut vu après le rendu (un seul plan, même durée) : corrige `make_story.py`, relance-le, puis depuis `shorts/<slug>` : `bash $K/tools/patch_shot.sh <n° du plan> <partie>` refait ce plan (~10 min) et le remet dans la vidéo. Regarde toujours les planches (`tools/stills.sh`) AVANT le rendu complet. Mains d'une autre couleur (farine, gants) : `hands` dans CAST.

Rends dans l'ordre du calendrier. Quand tout est programmé, écris la semaine suivante de la même façon (2 nouvelles histoires + 1 suite par jour, d'après les meilleures performances) et remplace ce tableau.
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

Ce qui marche (vues YouTube au 2026-12-23) :
| Vidéo | Vues |
|---|---|
| Ici, mentir fait pousser une fleur 🌸 (P1) | 6 682 |
| Ici, chaque matin quelqu'un se réveille roi 👑 (P1) | 5 323 |
| Ici, à dix ans, tu reçois une lettre du futur ✉️ (P1) | 3 757 |
| Ici, les miroirs montrent demain 🪞 (P1) | 2 771 |
| Qui est sorti de la porte rouge ? ⏳ (midi, P2) | 2 412 |
| La plupart des suites (P2, P3, P4) | 900 à 1 400 |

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
  Le 1er plan est un gros plan expressif (visage choqué/effrayé), pas un plan large vide : c'est aussi la couverture TikTok.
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
- **TikTok** : un 2e `publish` séparé, même `mediaIds`, sur `["conn_c6dc0343787664ca"]`, avec `scheduledAt` = le même créneau que YouTube (ISO avec décalage, ex. `2026-12-20T12:15:00-05:00`).
  Appelle d'abord `get_publish_options` (conn_c6dc0343787664ca) : `canPost` doit être vrai.
  `content` : titre de l'épisode (ligne 1) + 1 phrase d'accroche + « Abonne-toi pour la partie N ! » + `#danscemonde #histoire #mystère #animation #pourtoi #fyp`.
  `options.tiktok` : `privacyLevel: "PUBLIC_TO_EVERYONE"`, `isAigc: false`, `postMode: "direct"`, `videoCoverTimestampMs: 1000` (la couverture = le gros plan + l'accroche du plan 0 ; pas de title pour une vidéo).
- **TikTok 100 % automatique (demande de l'utilisateur, 2026-12-23 : il ne veut rien avoir à cliquer).** L'envoi en brouillon dans la boîte TikTok est coupé (`tiktok.inboxFallback` = false dans `list_accounts`) : ne le réactive pas et n'utilise pas `postMode: "draft"` sans son accord.
  Si la limite TikTok d'Uplika est pleine (`tiktok_creator_cap`), Uplika réessaie tout seul chaque heure pendant 12 h après l'heure prévue.
  Au début de chaque série, regarde les posts TikTok de la veille (`list_posts`) : un post n'est vraiment en ligne que s'il a un `permalink`. « published » avec un avertissement « inbox » = brouillon, PAS en ligne.
  Post échoué avec `tiktok_creator_cap` : `retry_post` une fois ; s'il échoue encore, dis-le clairement dans le résumé.
- Ne supprime jamais un post. Vérifie avec `get_post` à la fin.

## 5. Garder la mémoire de la série
Mets à jour `shorts/series.md` (règle, mystères, cliffhanger, ce que la partie suivante doit faire) et
`shorts/posted.md` (date, heure, titre, id du post), puis :
```bash
git add -A && git commit -m "Épisodes du <date>" && git push origin HEAD:blocky-world-shorts
```
