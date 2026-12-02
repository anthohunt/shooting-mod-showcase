# Revue 02/12 — shooting-mod-showcase : FINI

- Branche : https://github.com/anthohunt/shooting-mod-showcase/tree/revue-0212 (non fusionnée dans `main`)
- Comparaison avec main : https://github.com/anthohunt/shooting-mod-showcase/compare/main...revue-0212
- CI verte (push, tests + vérifications hors ligne) : https://github.com/anthohunt/shooting-mod-showcase/actions/runs/46908316353
- CI verte (lancement manuel, avec vérification en ligne de tous les liens) : https://github.com/anthohunt/shooting-mod-showcase/actions/runs/46908331724
- Audit complet : [docs/audit-0212.md](audit-0212.md) (26 critiques)

## Ce qui a été fait sur la branche

1. La branche `refonte` (README avec les vraies captures `docs/demo*.webp` et le diagramme `docs/architecture*.svg`) est fusionnée dans `revue-0212`. J'ai vérifié les captures : ce sont des images de l'outil réel, et les commentaires y sont signés « Reviewer » (aucun nom de personne).
2. Les README EN et FR sont réécrits par-dessus : démo en ligne et avertissement « vitrine » en tête, définition de « mod » et de « table de montage », sections Pourquoi / Limites / Contenu du dépôt / Licence, ligne « Vidéos » cassée réparée, URL canoniques, méthode du banc de rendu précisée.
3. `.claude/settings.json` (bypassPermissions et adresse e-mail) est retiré de l'arbre, et `.gitignore` ajouté.
4. `scripts/check_readme.py` vérifie la parité EN/FR (sections et images), les liens relatifs et l'absence de données privées dans tous les fichiers suivis. L'option `--online` teste tous les liens externes. Il est couvert par 9 tests pytest.
5. Workflow GitHub Actions `checks` : tests et vérifications hors ligne à chaque push ; liens en ligne chaque semaine et à la demande.

## Critiques de l'audit

| # | Critique (résumé) | Statut |
|---|---|---|
| C1 | `.claude/settings.json` publié (bypassPermissions, e-mail) | **fait** dans l'arbre ; **à valider par Anthony** : le fichier reste dans l'historique de `revue-0212` (commit `353eb50`). Fusionner en *squash*, puis supprimer la branche. |
| C2 | Fichiers `__pycache__` commités | **fait** (retirés, `.gitignore`) |
| C3 | Aucune image ni vidéo | **fait** (captures réelles de `refonte` en tête) |
| C4 | `main` montre la version la plus faible ; trois branches divergentes | **à valider par Anthony** : fusionner `revue-0212` dans `main`, puis supprimer `refonte` et `revue-0212` |
| C5 | Démo enterrée ligne 34 | **fait** (lien « ▶ Live review page » ligne 7) |
| C6 | Chiffres sans preuve, vidéos sans lien | **fait en partie** : méthode du banc précisée (600 images, 12 navigateurs, portable 32 threads), vidéos liées vers la fiche La Boucle. **À valider par Anthony** : les chiffres 951 img/min et 7 min 16 restent déclaratifs (aucune trace dans le dépôt) ; « 20 vidéos / 16 règles » retiré. |
| C7 | Trois noms pour un projet ; « shooting » ambigu | **fait en partie** : titre unique « mod tournage » dans les deux README. **À valider** : renommer le dépôt (proposé ci-dessous). |
| C8 | « mod » non défini, Claude Code jamais nommé | **fait** |
| C9 | Anglais calqué sur le français | **fait en partie** : « scenario » → « script », « In service » → « In use », « critiqued by a fresh agent » retiré, « 7 min 16 » → « 7:16 ». J'ai gardé « editing table », qui est imprimé dans les captures, et je le définis une fois. |
| C10 | « The videos on this site » | **fait** (phrase retirée) |
| C11 | Titre FR non traduit, durées incertaines, dépôt La Boucle | **fait** : vidéo décrite en anglais, aucune durée non prouvée, lien vers la fiche publique. Le lien vers le dépôt `la-boucle-module` a été retiré, car je ne peux pas le vérifier depuis cette session. **À valider** : le remettre s'il est public. |
| C12 | H1 tardif, accroche abstraite | **fait** (H1 ligne 3, accroche, puis démo et capture) |
| C13 | Pas d'architecture | **fait** (diagramme de `refonte`) |
| C14 | Aucun exemple concret d'entrée/sortie | **non fait** : il faut un extrait réel de scénario tiré du code privé, que je n'ai pas. Je n'invente pas d'exemple. |
| C15 | Pas de limites | **fait** (section Limits/Limites) |
| C16 | Pas de licence | **fait en partie** : section « No license is granted / © Anthony Hunt ». **À valider** : ajouter un fichier `LICENSE` si tu veux une licence ouverte (ex. CC BY 4.0 pour textes et images). |
| C17 | Contrôle de données privées limité aux README | **fait** (tous les fichiers suivis + parité des images) |
| C18 | Identité git incohérente | **fait pour les nouveaux commits** (Anthony Hunt + adresse noreply GitHub). **Non fait** pour l'historique : réécrire `main` est interdit. |
| C19 | Quota de commentaires hors sujet | **fait** (retiré) |
| C20 | Tics du français (« fils », « bible », « agent neuf ») | **fait** (passages remplacés ou retirés) |
| C21 | Topics maigres | **à valider par Anthony** (proposés ci-dessous) |
| C22 | URL non canoniques | **fait** dans le README ; le champ homepage GitHub est **à valider** (ci-dessous) |
| C23 | La fiche ingevision.cloud n'a ni capture propre ni og:image propre | **à valider par Anthony** (geste de production ci-dessous) |
| C24 | Pile sans versions, edge-tts fragile | **fait en partie** : la dépendance au réseau d'edge-tts est signalée dans Limites. Les versions ne sont pas données : elles ne sont pas connues depuis ce dépôt. |
| C25 | pytest 8/9 incohérent ; test des liens en ligne à chaque push | **fait** (les `.pyc` de pytest 9 sont supprimés ; le test des liens en ligne tourne chaque semaine et à la demande) |
| C26 | Aucun badge | **fait** (badge CI et lien démo) |

Constats en plus de l'audit :

- La CI en ligne a montré que LinkedIn répond 429 aux robots. C'est maintenant un avertissement, plus un échec.
- Tous les autres liens répondent : la-boucle-en, sumo2-0 et ingevision.cloud.
- Je n'ai pas pu inspecter la démo en ligne depuis cette session (le proxy bloque `montage.ingevision.cloud`). **À valider par Anthony** : la parcourir pour vérifier qu'aucun nom réel de relecteur n'y apparaît.
- « SuMo » est conservé tel que dans `refonte`. **À valider** : ce n'est pas un nom de client.

## Réglages GitHub proposés (rien n'a été changé)

- **Description** : `Claude Code extension that turns a script into a narrated demo video, filmed on the real app or animated, reviewed on a shared page. Showcase; code is private.`
- **Topics** : `claude-code`, `showcase`, `ai-agents`, `demo-video`, `video-generation`, `text-to-speech`, `ffmpeg`, `playwright`, `gsap`
- **Site (homepage)** : `https://ingevision.cloud/en/?p=mod-tournage`
- **Nom** (facultatif, GitHub redirige l'ancien) : `mod-tournage` ou `demo-video-mod`
- **Branches** : après fusion, supprimer `refonte`, `revue-0212` et `claude/revue-shooting-mod-showcase-wntrlk`

## Gestes de production à valider

1. Fusionner `revue-0212` dans `main` en *squash* : l'historique de `main` ne contiendra pas `.claude/settings.json`.
2. Sur ingevision.cloud, fiche `mod-tournage` : afficher `https://ingevision.cloud/img/mod-tournage.webp`, qui existe mais n'est utilisé nulle part, et le mettre en `og:image` à la place de l'affiche de La Boucle. Prévoir une version EN, car le texte de l'image est en français.
3. Ouvrir https://montage.ingevision.cloud/la-boucle-en/ et https://montage.ingevision.cloud/sumo2-0/ pour vérifier qu'aucun nom réel de relecteur n'y apparaît.
