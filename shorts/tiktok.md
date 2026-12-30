> **30/12/2026 : TikTok arrêté à la demande de Miguel.** 6 posts gardés en brouillon, rien supprimé.

# TikTok @fr.en.leons (Uplika `conn_c6dc0343787664ca`)

Miguel, 2026-12-25 : « Continue à poster sur TikTok tt les vidéos met les aussi et assure-toi qu'ils sont bien postés, et s'il y a un problème corrige-le et repost. » (remplace son message du 24/12.)

## Méthode
- 3 vidéos par jour (confirmé par Miguel le 25/12), 12 h 15 / 17 h 15 / 19 h 15 (Toronto), dans l'ordre du calendrier ci-dessous. Une partie sort toujours après la partie d'avant.
- À chaque réveil : programmer les créneaux des **48 prochaines heures** (le fichier envoyé à Uplika expire après 48 h) : media_presign (aiGenerated false) → PUT → media_complete → publish avec `scheduledAt` et `options.tiktok` = `{"privacyLevel":"PUBLIC_TO_EVERYONE","postMode":"direct","isAigc":false,"videoCoverTimestampMs":1000}`. Pas de `publishAt`.
- Texte : « titre avec emoji (Partie N) » + 1 phrase d'accroche + « Abonne-toi pour la partie N+1 ! » + `#danscemonde #histoire #mystère #animation #pourtoi #fyp`. Pour les anciennes, reprendre le texte du vieux post (`get_post`, numéros dans posted.md).
- Les vidéos marquées (brouillon Uplika) existent déjà : `update_post` avec un nouveau mediaIds + scheduledAt, pas de nouveau post.
- **Vérifier chaque post passé** : il est en ligne SEULEMENT s'il a un `permalink`. `externalId` qui commence par `v_inbox` = resté en brouillon dans TikTok, donc pas en ligne. « tiktok_creator_cap » : Uplika réessaie toutes les heures pendant 12 h ; si le post finit en échec, le renvoyer (`retry_post`) ; « tiktok_publish_unknown » : regarder d'abord `list_channel_posts`, pour ne pas publier deux fois.
- `inboxFallback` reste à **false** (sinon tout repart en brouillon).
- Ne rien supprimer.

## État au 25/12
En ligne avant ce jour : cadeau P1, pluie P2. Les 18 autres posts du 18 au 23/12 étaient restés dans la boîte de brouillons TikTok : ils sont renvoyés avec ce calendrier.

## Calendrier (✅ programmé · 🟢 en ligne, lien vérifié)
| Jour | 12 h 15 | 17 h 15 | 19 h 15 |
|---|---|---|---|
| 25/12 | fleurs P1 🟢 (16 h 10) post_b623f1cc757b7ef5 | pluie P1 🟢 post_6fc4705fe8dc0f22 | miroirs P1 🟢 post_1a8a4ece340a925b |
| 26/12 | cadeau-2 P2 🟢 post_caee324af8f6b087 | fleurs-2 P2 🟢 post_e1f131e3a020c5f5 | statues P1 🟢 post_15ad572da20c3f04 |
| 27/12 | fleurs-3 P3 🟢 post_8256126d03778c09 | minuit P1 🟢 post_0fc098c9857f32f4 | pluie-3 P3 🟢 post_2abf5ea41393163b |
| 28/12 | miroirs-2 P2 🟢 post_0dc01421e92cd4ee | minuit-2 P2 🟢 post_18a49a5190e7bd49 | couronne-noire P1 🟢 post_1e596ef766f8bd84 |
| 29/12 | secrets P1 🟢 post_f60bb496ae9b27a3 | minuit-3 P3 🟢 post_505e8c76d7b1c9fc | statues-2 P2 🟢 post_d18ecee63f3331fe |
| 30/12 | reves-tele P1 ✅ post_dadc09572dc3ea83 | couronne-noire-2 P2 ✅ post_269282e62f15abc0 | reves-tele-2 P2 ✅ post_18661fa3dc7d83dc |
| 31/12 | voeu P1 ✅ post_8621fa73fcd6001d | photos P1 ✅ post_735464253586d7bb | minuit-4 P4 ✅ post_6cb3deff6128f337 |
| 01/01 | bonheur P1 (à la place de voeu-2, jamais rendue) | couronne-noire-3 P3 | annees P1 (à la place de cadeau-3, jamais rendue) |
| 02/01 | porte-interdite P1 | lettre-du-futur P1 | cle P1 (brouillon Uplika post_6d638e0991685772) |
| 03/01 | porte-interdite-2 P2 | lettre-du-futur-2 P2 | bouton P1 (brouillon Uplika post_9c7bc8d092b5577c) |
| 04/01 | porte-interdite-3 P3 | lettre-du-futur-3 P3 | fil P1 |
| 05/01 | porte-interdite-4 P4 | lettre-du-futur-4 P4 | telephone P1 |
| 06/01 | livre P1 | bus P1 | arbre P1 |
| 07/01 | ascenseur P1 | ballon P1 | radio P1 |
| 08/01 | secrets-2 P2 (français) | colis-en P1 | peur-en P1 |

À partir du 09/01 : les vidéos de janvier déjà faites, dans l'ordre du calendrier YouTube (DAILY.md), jusqu'à la dernière. Garder les fichiers `shorts/*/out/*.mp4` tant qu'ils ne sont pas en ligne sur TikTok.
