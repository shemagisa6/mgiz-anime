# Routine quotidienne : 3 Shorts « Dans ce monde… » par jour

Chaînes (via le connecteur Uplika) : YouTube **Dans ce monde** (ex-Mceee) `conn_414b7099261e63ec` **et TikTok** @fr.en.leons `conn_c6dc0343787664ca` (demandé par l'utilisateur le 2026-12-18 : « poster les vidéos aussi sur TikTok »).
L'utilisateur a demandé (2026-12-17) : 3 vidéos par jour, publiées automatiquement, sans fin.
Dépôt : `shemagisa6/mgiz-anime`, branche **blocky-world-shorts** (pas main).
Tout est en français. Voix : l'utilisateur veut ElevenLabs (voix Hugo, id `ma0VAF0g0SUBIfA6Hu3t`, modèle eleven_v4, 1 seule génération) quand le forfait a assez de crédits (`account_get_usage` ; ~1 550 crédits par vidéo, plan gratuit 10 000/mois, remise à zéro vers le 12 du mois). Sinon Piper `fr_FR-tom-medium` (Tom). Une histoire garde de préférence la même voix d'une partie à l'autre. Si la voix ElevenLabs fait < 90 s : `ffmpeg -af atempo=0.97`.

## 0. Préparer la machine
```bash
bash .claude/skills/blocky-world-shorts/kit/tools/setup.sh
mkdir -p ~/.claude/youtube && cp .claude/youtube/voice.md ~/.claude/youtube/voice.md
```
Les skills YouTube `yt-*` (pack MIT de Jake Schincariol, ajouté le 2026-12-18 à la demande de l'utilisateur) sont aussi dans `.claude/skills/`. Ils écrivent et analysent, ils ne publient rien.
Le skill est dans `.claude/skills/blocky-world-shorts/` (lis son SKILL.md et ses références avant d'écrire).
`K=.claude/skills/blocky-world-shorts/kit`. Chaque épisode vit dans `shorts/<slug>/` et son
`make_story.py` importe `shorts/lib_story.py` (cast récurrent : moi, lea, boulanger, mamie, papi, maman, maire).

## 1. Choisir les 3 épisodes du jour
Lis `shorts/series.md` (journal des histoires) et `shorts/posted.md` (ce qui est publié).
- **Données d'abord** (ajouté le 2026-12-18 à la demande de l'utilisateur) :
  - `get_insights` sur le dernier post YouTube de chaque histoire ouverte (ids dans posted.md) → vues et j'aime.
  - `list_replies` sur les posts des 3 derniers jours (YouTube et TikTok) → ce que les gens demandent, devinent ou débattent.
    Note-le dans series.md sous l'histoire concernée et sers-t'en dans la partie suivante (une théorie de commentaire peut devenir le twist).
    Ne réponds jamais publiquement à un commentaire sans l'accord de l'utilisateur.
- 2 suites : la Partie suivante des 2 histoires ouvertes **qui ont le plus de vues** (à égalité : la plus ancienne). Une histoire dont la
  Partie 1 a plus de 1 000 vues et pas encore de Partie 2 passe avant tout le reste. Suis « Partie N doit » dans series.md.
- 1 nouvelle histoire : prends une idée de `shorts/tendances.md` (barre-la une fois utilisée). Chaque lundi, refais la recherche
  (`search_youtube_videos` q « dans ce monde », country FR, format shorts, period 1m ; et « in this world », US) et ajoute
  en haut de tendances.md ce qui a changé et 5 nouvelles idées originales (jamais une copie d'un titre existant).
- Titre d'une **nouvelle** histoire : « Dans ce monde, <règle qui touche tout le monde> <1 emoji> (Partie 1) » (c'est ce que les gens
  tapent et le nom de la chaîne). Les suites gardent le titre de leur Partie 1.
- Une histoire se termine en 3 à 4 parties ; la dernière partie peut finir sans cliffhanger mais garde « Abonne-toi ».
- Garde au plus 6 histoires ouvertes à la fois.

## 2. Règles de l'utilisateur (toujours)
- Histoire intrigante, au moins 265 mots (la voix est resserrée ensuite, il faut rester ≥ 1 min 30), vidéo d'au moins 1 min 30.
- Couper au moment le plus fou (cliffhanger).
- Dernière phrase : « Abonne-toi pour la partie deux ! » (pour une Partie N : « …pour la partie <N+1> ! » en lettres).
- Titre : nouvelle histoire « Dans ce monde, … <1 emoji> (Partie 1) » ; les histoires commencées avec « Ici, … » gardent leur titre. Une Partie 2+ commence par un rappel d'une phrase.
  L'objet étrange (porte, lettre, minuit…) doit tenir dans les 40 premiers caractères : c'est ce qu'un téléphone affiche (règle yt-package).
- **Accroche à l'écran (méthode yt-script / yt-shorts, ajoutée le 2026-12-18)** : la 1re phrase pose la règle étrange ou la question,
  et le 1er plan affiche dès 0 s un texte de 2 à 3 mots MAX, différent des mots prononcés, en gros :
  `{"type": "title", "t": 0, "dur": 2.4, "text": "NE DORS PAS", "y": 0.16, "size": 140}` (dans `fx` du plan 0).
  Le 1er plan est un gros plan expressif (visage choqué/effrayé), pas un plan large vide : c'est aussi la couverture TikTok.
- Même cast, mêmes lieux, mêmes looks d'une partie à l'autre.

## 3. Fabriquer chaque vidéo (une à la fois)
Suis les étapes du skill : script.txt → `python3 $K/tools/tts_local.py script.txt voice.mp3`
→ `python3 $K/tools/align.py voice.mp3 --script script.txt --lang fr --out work`
→ `python3 $K/tools/tighten.py voice.mp3 work/words.json` (coupe les silences > 0,38 s par le milieu, méthode yt-edit :
  ~8 s de pauses en moins, rythme plus nerveux ; s'il dit STOP, la voix passerait sous 90 s → allonge le script et refais la voix)
→ make_story.py → story.json → stills (vérifie le storyboard !) →
`node $K/tools/render.mjs video story.json work/words.json work/video.mp4 --workers 3`
→ `python3 $K/tools/finish.py story.json work/words.json work/video.mp4 voice.mp3 out/<slug>-partie-<N>.mp4`.
Contrôle : planche QA (`ffmpeg -i out.mp4 -vf "fps=1/3.5,scale=216:384,tile=7x4" -frames:v 1 qa.jpg`),
regarde-la, corrige les plans ratés (render.mjs frames "S-E" --clean puis découpe/concat), durée ≥ 90 s,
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
- Créneaux (America/Toronto) : **12 h 15, 17 h 15, 19 h 15** (vidéo 1, 2, 3), sur le **premier jour dont les 3 créneaux sont libres** dans `shorts/posted.md` et dont 12 h 15 n'est pas déjà passé. Jamais plus de 3 vidéos le même jour.
- Sans `scheduledAt` (l'envoi part tout de suite ; YouTube rend la vidéo publique à `publishAt`).
- Si la réponse est `youtube_quota_exhausted` : `update_post` avec `scheduledAt` = `resetsAt` + 5 min
  (et renvoie toutes les options youtube, elles sont remplacées en entier). Ne réessaie pas en boucle.
- **TikTok** : un 2e `publish` séparé, même `mediaIds`, sur `["conn_c6dc0343787664ca"]`, avec `scheduledAt` = le même créneau que YouTube (ISO avec décalage, ex. `2026-12-20T12:15:00-05:00`).
  Appelle d'abord `get_publish_options` (conn_c6dc0343787664ca) : `canPost` doit être vrai.
  `content` : titre de l'épisode (ligne 1) + 1 phrase d'accroche + « Abonne-toi pour la partie N ! » + `#danscemonde #histoire #mystère #animation #pourtoi #fyp`.
  `options.tiktok` : `privacyLevel: "PUBLIC_TO_EVERYONE"`, `isAigc: false`, `postMode: "direct"`, `videoCoverTimestampMs: 1000` (la couverture = le gros plan + l'accroche du plan 0 ; pas de title pour une vidéo).
- Ne supprime jamais un post. Vérifie avec `get_post` à la fin.

## 5. Garder la mémoire de la série
Mets à jour `shorts/series.md` (règle, mystères, cliffhanger, ce que la partie suivante doit faire) et
`shorts/posted.md` (date, heure, titre, id du post), puis :
```bash
git add -A && git commit -m "Épisodes du <date>" && git push origin HEAD:blocky-world-shorts
```
