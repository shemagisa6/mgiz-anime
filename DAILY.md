# Production en continu : 3 Shorts « Dans ce monde… » par jour

Chaîne (via le connecteur Uplika) : YouTube **Dans ce monde** (ex-Mceee) `conn_414b7099261e63ec`, **et TikTok** @fr.en.leons `conn_c6dc0343787664ca` (utilisateur, 2026-12-25 : « Continue à poster sur TikTok, toutes les vidéos, assure-toi qu'elles sont bien postées, et s'il y a un problème corrige et reposte »). Méthode, calendrier et vérification TikTok : `shorts/tiktok.md`, à suivre à CHAQUE réveil.
L'utilisateur a demandé (2026-12-17) : 3 vidéos par jour, publiées automatiquement, sans fin.
Dépôt : `shemagisa6/mgiz-anime`, branche **blocky-world-shorts** (pas main).
Tout est en français.

## RÈGLES DU 30/12/2026 (Miguel) : elles passent avant tout ce qui suit
- **Plus de TikTok** (« tiktok ta plus besoin de poster juste concentre toi sur ytb »). Les 6 posts TikTok sont en brouillon : ne pas les relancer, ne pas les supprimer.
- **Objectif : monétisation YouTube avant l'été 2027.** « Je veux tu fasses le plus de videos et shorts possible et que tu les programmes avant la fin de l'abonnement claude » (15/01/2027), jusqu'à 4 mois d'avance. Travail sans pause.
- **Une vidéo longue par jour** (16:9, 15 min max), en plus des 3 Shorts par jour. Histoires originales qui gardent l'attention, **horreur comprise** (peur sans sang : ça reste regardable par des enfants).
- **Garder tout ce qu'il a appris** : « In this town, … », voix US, style blocs, règle étrange, fond.mp3, pas de souffle, Shorts ≤ 1 min 17, jamais d'étiquette IA, rien supprimer.
- Il veut un **rapport le matin du 31/12** de tout ce qui a été fait pendant la nuit.
- **Limites réelles** : 10 envois YouTube par 24 h ; un média Uplika expire 48 h après l'envoi (donc envoyer sur YouTube en privé avec `publishAt`, tout de suite).

### Vidéos longues : mode d'emploi
- Un dossier par chapitre : `shorts/film-<nom>-1..N/` (`script.txt` ≈ 190 mots, `lang` = en, fichier vide `long`, `make_story.py` qui finit par `fin("chN", [mots en jaune])`). Boîtes à outils : `shorts/lib_film.py`, `shorts/lib_count.py`.
- Voix : `voices.sh film-<nom>-1 …` (≈ 5 min par chapitre). Scènes : `python3 make_story.py`, puis `render.mjs stills story.json work/words.json work/st`.
- Rendu et montage : `setsid nohup bash $K/tools/film.sh <nom> <N> > /tmp/film-<nom>.log 2>&1 &` → `shorts/film-<nom>-1/out/film-<nom>.mp4` (même verrou que `queue.sh`).
- **Miniature 16:9** : une ligne par film dans `shorts/thumbs.txt` (décor, personnage, 2 à 4 mots), puis `python3 $K/tools/thumb.py -d <film>` (brouillon dans `/tmp/bws-thumb/<film>/draft.jpg`) et sans `-d` pour la version finale `shorts/thumbs/<film>.jpg` → `thumbnailMediaId`.
- **Titre, description et tags d’un Short de l’atelier** : `python3 kit/tools/short_meta.py <slug>` (titres dans `shorts/shorts_titles.txt`). Contrôle d’un film fini : `kit/tools/film_qa.sh <mp4> <planche.jpg>`.
- **Publier un film** (1 par jour, 15 h 30 Toronto = 20:30 UTC, à partir du 01/01) : `python3 kit/tools/film_meta.py <film>` donne le titre, la description et les tags ; miniature `shorts/thumbs/<film>.jpg` (16:9) ; privé + publishAt ; noter dans `posted.md`. Compte dans les 10 envois par 24 h. Couleurs à vérifier dans Blender : neige `#cdd8e6`, lave `glow` ≤ 0,25 (plus fort = rose).
- **Rendu rapide (30/12)** : Blender calcule 1 image sur 2 ou 4, `tween.py` (RIFE) fabrique les autres et renvoie à Blender celles dont il n'est pas sûr. `--full` pour tout calculer. Machine neuve : `bash $K/tools/setup_tween.sh` après VoiceStudio et Blender.

- **Format compact (30/12)** : tout un film dans UN fichier `shorts/lib_<nom>.py` (`CH = ["""ch1""", …]`, `run = chapters(…)`), une ligne par plan : `TEXTE | DÉCOR/LUMIÈRE | ACTEURS | CAMÉRA | SONS`. Syntaxe complète en tête de `shorts/lib_go.py`. Relancer `python3 lib_<nom>.py` après chaque correction. Un Short : `python3 $K/tools/mk.py < fichier` (blocs `@@ slug`).
- **Aperçu avant la voix** : `bash $K/tools/pv.sh <nom> 1 4`, `$K/tools/preview.sh <slug>` ; planches : `tools/all.py sortie.jpg slug slug`, plans choisis : `tools/pick.py sortie.jpg slug:1,2`. Toujours regarder toutes les images avant de mettre en file.
- **L'atelier** : `setsid nohup bash $K/tools/atelier.sh >> /tmp/atelier.log 2>&1 &` lit `shorts/atelier.txt` (`film <nom> <chapitres>` ou `short <slug> <partie>`), fait la première ligne pas finie (voix, scènes, rendu), recommence. Ajouter des lignes quand on veut. Machine neuve : réinstaller (setup), puis le relancer, il saute ce qui est fini.
- **Durée d'un film : plus de 8 minutes** (pubs au milieu possibles une fois monétisé) : environ 1 400 mots en 8 chapitres ; `voices.sh` ajoute 0,38 s de respiration en fin de phrase, puis `slow.py` ralentit un peu tout le film (même vitesse partout) pour arriver à 8 min 10.
- **Pas de voix pendant un rendu** (mesuré le 30/12) : les deux ensemble se gênent, le rendu passe de 2,0 à 3,5 s par image et la voix prend 5 fois plus de temps. `voix.sh` existe mais ne sert à rien sur 4 cœurs.
- Fin d'un film : une question qui donne envie de commenter. Commit : `bash $K/tools/ci.sh "message"`.

| Film | Sujet |
|---|---|
| secrets (7) | le nombre de secrets sur la tête, fin nouvelle (la petite sœur) |
| count (7) | horreur : ne compte jamais les gens à table |
| door (8) | horreur : la porte |
| sign (8) | le panneau du village compte des gens que personne ne voit ; monde gris (`grey=True` sur un décor) |
| houses (8) | les maisons ont faim ; elles mangent ce que plus personne ne veut |
| phone (8) | la cabine qui ne ment jamais ; le papa au bout du fil ; la question sans réponse |
| school (8) | ne sois jamais le dernier à l'école ; l'horloge qui triche ; la dame du banc |
| store (8) | on peut rendre ses parents ; le papa qui dit toujours non |
| tide (8) | la mer monte la nuit ; l'homme au ciré jaune cherche sa fille (Nan, 80 ans) |
| laugh (8) | rire est interdit ; le monstre poli qui attend la fin de la blague depuis 1926 |
| train (8) | à 10 ans ton ami imaginaire prend le train ; le contrôleur est un enfant qui a oublié le sien |
| lava (8) | le sol est de la lave à 15 h ; seuls les « pardon » la refroidissent |
| asleep (8) | tous les adultes s'endorment lundi à 16 h 12 ; 400 enfants, une chèvre, et ce que les parents retenaient derrière la porte : le Souci |
| sitter (8) | chaque baby-sitter reçoit la même liste de 8 règles ; la liste ne protège pas l'enfant, elle protège la baby-sitter |
| missing (8) | les avis de recherche sortent un jour trop tôt ; « disparu » veut dire que plus personne ne te regarde |
| august (8) | le 31 août se répète depuis 412 jours ; quelqu'un garde les jours dans un bocal pour ne pas partir |
| show (8) | jeu télé du samedi : trois portes, ce que tu as perdu ; on gagne seulement en jouant pour quelqu'un d'autre |
| light (8) | horreur : le phare regarde la ville, pas la mer ; il cherche ce qui mange les souvenirs, le gentil marchand de rideaux |
| room (8) | à chaque anniversaire la maison pousse une pièce remplie de ce dont tu auras besoin ; la mienne est vide (c'est moi qui l'ai remplie) |
| hide (8) | une partie de cache-cache commencée en 1989 ; dans l'arbre, 5 minutes = 4 mois ; « il y a un garçon au fond » |
| goose (8) | drôle : le maire est une oie (loi de 1700) ; le traducteur ment, une fille parle vraiment oie ; l'étang devenu parking |
| truck (8) | horreur : le camion de glaces de 3 h du matin a tous les goûts du monde ; il collectionne les malins ; il n'a pas de vanille |
| pets (8) | une heure par an les animaux parlent ; cette année ils disent tous « ne le laissez pas entrer » : ce qui marche derrière le facteur ; « qui est un bon chien ? » |
| snow (8) | touchant/enquête : il neige à chaque mensonge ; quelqu'un ment depuis des jours : « I'm fine » |
| costume (8) | drôle/touchant : une nuit par an le costume devient vrai ; un monstre est venu déguisé en garçon normal ; « great costume! » |
| fog (8) | horreur/drôle : le brouillard vient du lac, on tient la main de quelqu’un… la mauvaise sœur est trop gentille ; seules les insultes prouvent que c’est la vraie |
| candy (8) | comédie policière : les bonbons sont interdits ; contrebande, mot de passe « broccoli », et le mot « Half? » dans l’emballage |
| watch (8) | horreur : il faut toujours surveiller l’homme sur la colline… il ne nous menaçait pas, il montait la garde contre la chose derrière nous |
| knock (8) | comédie/mystère : ça cogne sous le plancher, compte à rebours ; ce sont les voisins du dessous qui demandent le silence et tiennent la ville |
| market (8) | 9 règles pour la nuit au supermarché ; ne jamais croire celles en rouge |
| bank (8) | on vend ses souvenirs ; le petit frère que plus personne ne se rappelle |
| monster (8) | à 7 ans, chaque enfant reçoit un monstre ; le mien se fait virer |
| flowers, mirrors, midnight, rain, crown (8 chacun) | versions longues des Shorts français qui ont marché, fins nouvelles |
| letters, dreams, statues, thread (8 chacun) | lettre du futur, rêves à la télé, statues sous la neige, fil rouge |

État de chaque vidéo : `/tmp/atelier.log` et `shorts/posted.md`. **Calendrier : films, 1 par jour dès le 01/01 ; Shorts, 3 par jour dès le 16/01 (complet avant).** Alterner horreur, drôle et touchant ; jamais deux histoires du même genre le même jour.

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

### ON CONTINUE JUSQU'À LA FIN DE L'ABONNEMENT (utilisateur, 2026-12-26 au soir : « je veux tu continues a produire des videos jusqu'a la fin de l'abonnement claude pro »)
- Remplace l'arrêt au 07/01 et la condition « seulement si ça perce ». Claude Pro est payé jusqu'au **15/01/2027** (il se renouvelle tout seul, sauf annulation ; si Miguel dit qu'il continue, on continue aussi).
- Donc 3 vidéos par jour, sans trou, jusqu'au 15/01 inclus : 24 vidéos de plus (08/01 → 15/01). Tout doit être rendu et programmé AVANT le 15/01, de préférence le 13/01.
- Miser sur ce qui marche : « Secrets » P1 (sortie le 25/12 à 17 h 15) a fait 8 883 vues et 263 j'aime en 29 h, 3 % de j'aime (Miguel voit 10 000 et 300 dans l'appli). Recette : quelque chose s'affiche SUR TOI et tout le monde le voit, puis on comprend que le secret, c'est toi. Les suites d'une vidéo qui perce passent en premier ; pas de suite pour les autres.
- Relever les vues (`get_insights`) à chaque réveil ; bilan à Miguel le 06/01.
- Une nouvelle niche se choisit AVEC Miguel : ne rien lancer dessus sans sa réponse.

### LES VIDÉOS RESTANTES : EN ANGLAIS, STYLE ROBLOX (utilisateur, 2026-12-25)
« le 20 qui reste, tu les fais tout en anglais » · « Fais-moi un vrai accent anglais » (pas l'accent français de Conteur) · « je veux que ça soit des personnages Roblox, A à Z » · « le personnage principal, c'est toujours le même modèle. Moi, j'aime pas ça. »
- **Ne plus rendre les versions françaises qui restaient** (dossiers sans `-en`), sauf `secrets-2`. On les garde, on n'efface rien. Ce qui est déjà publié ou programmé en français reste.
- Dossiers `shorts/<nom>-en` : `script.txt` (anglais), `lang` (= en), `make_story.py` (traduction des repères et des textes à l'image ; il rejoue le storyboard français avec `shorts/lib_en.py`).
- **Voix** : `kit/voices/narrator_us_ref.wav` (homme afro-américain, accent US, créée par description dans VoiceStudio, aucune vraie personne). `voices.sh` la prend tout seul quand `lang` = en.
- **Personnages** : `"style": "plastic"` dans story.json (corps d'avatar de jeu : torse, bras et jambes en blocs, tête ronde, sol à plots). **Un héros différent par histoire** (`HERO` dans `lib_en.py`), le même dans toutes les parties d'une même histoire. Jamais le logo ni le nom Roblox dans l'image ou le titre.
- **Première phrase : « In this town, … »**, jamais « In this world » (utilisateur, 2026-12-28 au soir : « tu commences les video en disant IN THIS TOWN »). Vaut pour ballon-en, coeur-en, bus-en, bonheur-en, ascenseur-en, radio-en, minuteur-en (ouverture refaite le 28/12) et pour toute nouvelle vidéo. Description : « In this town, … », `#inthistown`, mot-clé « in this town ». Les vidéos déjà programmées avant gardent « In this world ».
- Dernière phrase : « Subscribe for part two! ». Titres « Here, … <emoji> (Part N) », description et mots-clés en anglais (`#shorts #story #mystery #animation #inthistown`), `defaultLanguage: en`.
- Rendu : `tools/queue.sh colis-en:1 peur-en:1 …` → `shorts/<nom>-en/out/<nom>-en-partie-1.mp4`.

### Calendrier (une semaine d'avance)
Calendrier en cours (coche ✅ quand YouTube est programmé) :
| Jour | 12 h 15 | 17 h 15 | 19 h 15 |
|---|---|---|---|
| 25/12 | reves-tele P1 ✅ | secrets P1 ✅ | fleurs-3 P3 (fin) ✅ |
| 26/12 | cadeau-2 P2 ✅ | cle P1 ✅ | photos P1 ✅ |
| 27/12 | bouton P1 ✅ | fil P1 ✅ | secrets-2 P2 ✅ (miroirs-2 passe au 08/01) |
| 28/12 | telephone P1 ✅ | livre P1 ✅ | pluie-3 P3 (fin) ✅ |
| 29/12 | bus P1 ✅ | arbre P1 ✅ | statues-2 P2 ✅ |
| 30/12 | ascenseur P1 ✅ | ballon P1 ✅ | reves-tele-2 P2 ✅ |
| 31/12 | voeu P1 ✅ (Nouvel An, garder ce jour) | radio P1 ✅ | minuit-4 P4 ✅ (fin, garder ce jour) |
| 01/01 | bonheur P1 ✅ | annees P1 ✅ | colis-en P1 ✅ |
| 02/01 | peur-en P1 ✅ | doudou-en P1 ✅ | etiquette-en P1 ✅ |
| 03/01 | chaussures-en P1 ✅ | cloche-en P1 ✅ | masque-en P1 ✅ |
| 04/01 | deux-fois-en P1 ✅ | lit-en P1 ✅ | cent-mots-en P1 ✅ |
| 05/01 | couleurs-en P1 ✅ | taille-en P1 ✅ | fleurs-en P1 ✅ |
| 06/01 | miroirs-en P1 ✅ | couronne-noire-en P1 ✅ | pluie-en P1 ✅ |
| 07/01 | secrets-en P1 ✅ | lettre-du-futur-en P1 ✅ | reves-tele-en P1 ✅ |
| 08/01 | statues-en P1 ✅ | porte-interdite-en P1 ✅ | miroirs-2 P2 (français, laisse sa place du 27/12 à secrets-2) ✅ |
| 09/01 | secrets-2-en P2 ✅ | batterie-en P1 ✅ | cle-en P1 ✅ |
| 10/01 | minuit-en P1 ✅ | fil-en P1 ✅ | prix-en P1 ✅ |
| 11/01 | photos-en P1 ✅ | arbre-en P1 ✅ | bouton-en P1 ✅ |
| 12/01 | ombre-en P1 ✅ | telephone-en P1 ✅ | annees-en P1 ✅ |
| 13/01 | livre-en P1 ✅ | secrets-3-en P3 (fin) ✅ | ballon-en P1 ✅ |
| 14/01 | coeur-en P1 ✅ | bus-en P1 ✅ | bonheur-en P1 ✅ |
| 15/01 | ascenseur-en P1 ✅ | radio-en P1 ✅ | minuteur-en P1 ✅ |

**Envois YouTube, nouveau plan du 28/12.** Le quota d'envoi YouTube d'Uplika est partagé entre tous ses clients ; le 28/12 il était épuisé à 12:30 UTC et 4 envois ont échoué (`youtube_daily_cap`). Il se remplit à 08:00 UTC : **toujours programmer les envois juste après 08:00 UTC, jamais l'après-midi**, 10 par 24 h au maximum. Le fichier envoyé à Uplika expire 48 h après `media_presign`.
- 29/12 : 08:03 lettre-du-futur-en, 08:06 reves-tele-en, 08:09 secrets-en, 08:12 statues-en, 08:15 porte-interdite-en, 08:18 taille-en, 08:20 fleurs-en, 08:23 miroirs-en, 08:26 pluie-en, 08:29 couronne-noire-en. ✅ (10 arrivées et vérifiées)
- 30/12 : 08:40 secrets-2-en, 08:43 batterie-en, 08:46 cle-en, 08:49 minuit-en, 08:52 fil-en, 08:55 prix-en, 09:00 telephone-en, 09:03 annees-en, 09:06 livre-en, 09:09 secrets-3-en. ✅ (10 envois vérifiés)
- 31/12 : 08:50 photos-en, 08:53 arbre-en, 08:56 bouton-en, 08:59 ombre-en ✅ (fichiers renvoyés le 29/12 13:12 UTC, valables jusqu'au 31/12 13:11) ; 09:15 ballon-en, 09:18 coeur-en, 09:21 bus-en, 09:24 bonheur-en, 09:27 ascenseur-en, 09:30 radio-en ✅ tout programmé. Si la session redémarre pendant un `publish`, vérifier avec `list_posts` avant de recommencer (doublons).
- 01/01 : 09:00 minuteur-en ✅ programmé (post_83f261762ecf5d91, fichier valable jusqu'à 09:22 UTC le 01/01).
- Les 4 posts en échec du 28/12 (post_7efb63a5edef41a0, post_afabf258b03187c3, post_91ebb39c8e92b812, post_93b3a45ebe9d76f7) sont remplacés : ne pas les relancer (doublons), ne pas les supprimer.

Prêtes à programmer : plus rien, tout le calendrier YouTube jusqu'au 15/01 est programmé (30/12).

**Du 08 au 15/01 : TOUT EN ANGLAIS** (utilisateur, 2026-12-26 au soir : « Tout en anglais »). Calendrier choisi par Claude, à réordonner selon les vues.
- Chaque histoire garde les règles anglaises ci-dessus : héros nouveau dans `HERO`, voix « Narrator US », `lib_en.auto` à partir du storyboard français.
- Nouvelles A à E : à écrire directement en anglais, sur la recette de « Secrets » (quelque chose s'affiche SUR toi, tout le monde le voit, la famille cache pourquoi le tien est différent). Pistes : une batterie sur le front qui dit ce qu'il te reste ; un prix au-dessus de ta tête ; ton ombre qui montre ce que tu vas faire ; ton cœur que tout le monde entend ; un minuteur jusqu'à ta rencontre la plus importante.
- `voeu` (Nouvel An) et `cadeau` (Noël) ne se refont pas en janvier.
- **Avancement (27/12)** : TOUS les scripts et découpages anglais jusqu'au 15/01 sont écrits (`shorts/<nom>-en`), y compris la fin de Secrets (secrets-3-en) et les 5 nouvelles histoires écrites directement en anglais (batterie, prix, ombre, coeur, minuteur : `lib_en.new()` / `lib_en.done()`). Leurs voix se font toutes seules après la file de rendu en cours. Ensuite, pour chacune : `python3 make_story.py`, regarder les planches (`render.mjs stills`), puis `queue.sh` dans l'ordre du calendrier. Règle des ombres vivantes : personnage tout noir (`noir()` dans ombre-en), pas des formes plates.
- Date visée pour tout avoir programmé : le 13/01.

**secrets-2 : ✅ programmée le 27/12** (post_003bba83026dd118, envoi 12:20 UTC, publique le 27/12 à 19:15). taille-en est déplacée au 28/12 12:50 UTC, couronne-noire-en au 28/12 13:00 UTC (pluie-en 13:10, et ainsi de suite).
**✅ Fait le 27/12 à 08:01 UTC :** miroirs-2 (post_3005e8095c27156f) décalée sur YouTube au 08/01 à 19:15 Toronto, réponse sans erreur ni avertissement. À vérifier le 27/12 au soir : seule secrets-2 sort à 19:15.

Les 7 dernières cases (choisi par Claude le 26/12, Miguel dormait et a dit de décider) : les 7 parties 1 françaises qui ont le mieux marché, refaites en anglais avec un nouveau héros chacune. Leurs storyboards viennent du français par `lib_en.auto` (les phrases des deux scripts se suivent une par une).

Histoires du 03 au 07/01 : toutes écrites (scripts et storyboards dans `shorts/<nom>`, suites notées dans `shorts/series.md`).

**Changements du 26/12 au soir :** `secrets-en` prend la case de `statues-en` (Secrets marche 7 fois mieux) ; `statues-en` reste prête, pour le 08/01 ou après. `secrets-2` (partie 2 en français, texte et voix déjà prêts) passe en tête de la file de rendu.
Titres du lot 2 (écrit le 25/12) : 🧸 Ici, ton doudou monte la garde · 🏷️ Ici, une étiquette dit qui tu seras · 👟 Ici, tes chaussures décident où tu vas · 🔔 Ici, une cloche sonne si on pense à toi.
Titres du lot 1 : ☁️ Ici, le bonheur te fait flotter · ⌛ Ici, on paie avec ses années · 📦 Ici, tout ce que tu perds revient · 👻 Ici, la peur te rend invisible.


Défaut vu après le rendu (un seul plan, même durée) : corrige `make_story.py`, relance-le, puis depuis `shorts/<slug>` : `bash $K/tools/patch_shot.sh <n° du plan> <partie>` refait ce plan (~10 min) et le remet dans la vidéo. Regarde toujours les planches (`tools/stills.sh`) AVANT le rendu complet. Mains d'une autre couleur (farine, gants) : `hands` dans CAST.

Rends dans l'ordre du calendrier. Continue jusqu'au 15/01 (voir « ON CONTINUE JUSQU'À LA FIN DE L'ABONNEMENT »).
Titres : 🔢 Ici, tes secrets s'affichent sur ta tête · 📸 Ici, les photos bougent la nuit · 🔑 Ici, tout le monde naît avec une clé · 🔴 Ici, chaque maison a un bouton rouge · 🧵 Ici, un fil rouge sort de ton poignet · 📞 Ici, les téléphones appellent hier · 📖 Ici, un livre écrit ta vie tout seul · 🚌 Ici, un bus vient te chercher la nuit · 🌳 Ici, un arbre pousse quand tu nais · 🛗 Ici, l'ascenseur a un bouton de trop · 🎈 Ici, ne lâche jamais ton ballon · 🎆 Ici, le feu d'artifice écrit ton nom · 📻 Ici, la radio dit ce qui va arriver (emoji après le titre, puis « (Partie N) »).

**Visage qui clignote (trouvé et corrigé le 27/12)** : en style avatar, le visage rentrait dans la tête quand le personnage retombe d'un saut (`cheer`). Corrigé dans `chars.js`. Plans refaits : couronne-noire-en 2, 8, 14 ; chaussures-en 5 ; cloche-en 10 ; deux-fois-en 7, 13 ; cent-mots-en 5 ; couleurs-en 7 ; miroirs-en 12. ✅ Nouveaux fichiers envoyés à Uplika et remplacés dans les posts le 27/12 à 06:13 UTC. À chaque contrôle, regarder les plans de saut image par image, pas seulement les planches.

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
- Si la réponse est `youtube_quota_exhausted` : (ou `youtube_daily_cap`) : `update_post` avec `scheduledAt` = `resetsAt` + 5 min, ou un nouveau post si l'envoi a déjà échoué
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

## La machine s'éteint quand le tour se termine (constaté les 30 et 31/12)

- Dès que Claude envoie son message final, le conteneur peut s'arrêter et le rendu avec (30/12 : 12 h 44 → 17 h 31 UTC ; 31/12 : tout de suite après le rapport de 11 h 36 UTC).
- Donc : garder le tour ouvert avec des attentes courtes (`/tmp/w.sh`, moins de 10 min chacune) tant que l'atelier tourne. S'il faut finir le tour (répondre à Miguel), programmer d'abord un réveil 1 à 4 minutes plus tard, puis relancer `tools/atelier.sh` : il reprend là où il en était.

## PLUS DE FILMS LONGS (Miguel, 31/12 au soir)

« Les vidéos longues, tu peux les arrêter maintenant, j'en ai plus besoin […] Sur les 8 que tu as fait, tu les postes, mais le reste, tu n'as plus besoin de les faire ou les créer. Mais les shorts, tu continues comme d'habitude. »

- Ceci remplace « un film long par jour ». Les 8 films finis (secrets, pets, truck, fog, snow, candy, watch, hide) sortent du 1er au 8 janvier à 15 h 30 ; aucun autre n'est fabriqué ni publié. Les scripts et miniatures des 33 autres restent sur le disque (rien n'est supprimé).
- On continue seulement les Shorts : 3 par jour (12 h 15 / 17 h 15 / 19 h 15 Toronto), calendrier plein jusqu'au 15/01, puis les 99 Shorts de `shorts/atelier.txt` à partir du 16/01. YouTube seulement.
