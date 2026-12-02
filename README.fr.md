[English](README.md) · **Français**

# mod tournage

**Une extension de Claude Code qui fait d'un scénario une vidéo de démonstration commentée, filmée sur la vraie application ou animée, puis relue sur une page en ligne partagée.**

[![checks](https://github.com/anthohunt/shooting-mod-showcase/actions/workflows/checks.yml/badge.svg)](https://github.com/anthohunt/shooting-mod-showcase/actions/workflows/checks.yml) · **[▶ Table de montage en ligne](https://montage.ingevision.cloud/la-boucle-en/)** : une vidéo de 4 minutes en anglais, son script et les commentaires des relecteurs.

> Dépôt vitrine : le code de l'extension est privé. Ce README la décrit ; les captures ci-dessous viennent de l'outil en usage.

![La table de montage en ligne en usage : une vidéo animée, des clips d'un jeu VR, un commentaire horodaté et un commentaire sur le script (version anglaise)](docs/demo.webp)

<details><summary>Version française</summary>

![La table de montage en ligne en usage : une vidéo animée, des clips d'un jeu VR, un commentaire horodaté et un commentaire sur le script](docs/demo.fr.webp)

</details>

*La table de montage en ligne en usage.*

Ici, « mod » désigne un ensemble de commandes, de compétences et d'agents de Claude Code. La « table de montage » est la page de relecture de l'outil : les clips bout à bout, le script à côté, et les commentaires.

## Pourquoi

Une vidéo de démonstration demande d'écrire un texte, de l'enregistrer, de filmer l'application au bon rythme, puis de monter le tout, et de recommencer à chaque version du logiciel. L'extension confie ces étapes à des agents. L'auteur garde les décisions : il valide le scénario, regarde la vidéo et la commente.

## Ce qu'on fait avec

- **Scénario.** `/tournage <démo>` ouvre le projet et Claude écrit le scénario, séquence par séquence. Un titre qui finit par « · filmée » se tourne sur l'application ; les autres sont animées.
- **La voix d'abord.** Chaque séquence est lue en une seule prise edge-tts, qui donne le rythme des images. Les pauses viennent de la ponctuation (environ 1 s entre deux phrases, 0,35 s sur une virgule) et de ce dont l'image a besoin ; une pause de plus de 3,5 s n'est pas appliquée, une alerte la signale.
- **Un agent par séquence.** Il filme l'application (web dans Chrome, ou casque VR) ou rend une animation SVG et GSAP image par image.
- **Audit.** Chaque clip, puis la vidéo assemblée, est contrôlé (sauts, plans figés, images vides, silences) avant d'être montré à l'auteur.
- **Table de montage.** Un commentaire « à traiter » renvoie seulement sa séquence à son agent. Les versions V1, V2… gardent leur script et leurs commentaires.
- **Relecture en ligne.** Une adresse par démo. Les relecteurs donnent un nom, sans compte ; leurs commentaires reviennent dans la table locale.

## Architecture

![Architecture du mod tournage : vous validez le scénario ; la session chef confie une séquence par agent ; la voix donne le rythme, l'agent filme ou anime, l'audit valide le clip pour la table de montage ; la table est mise en ligne sur un VPS, les relecteurs y commentent et les commentaires sont rapatriés](docs/architecture.svg)

<details><summary>Diagramme en français</summary>

![Architecture du mod tournage : vous validez le scénario ; la session chef confie une séquence par agent ; la voix donne le rythme, l'agent filme ou anime, l'audit valide le clip pour la table de montage ; la table est mise en ligne sur un VPS, les relecteurs y commentent et les commentaires sont rapatriés](docs/architecture.fr.svg)

</details>

## État

- **En service depuis octobre 2026.** Construit en faisant une démo de 16 séquences de SuMo, un jeu de chaîne logistique sur le web et en VR (7 min 16, table privée).
- **Vidéos faites avec.** Une présentation de La Boucle, la méthode de l'auteur pour confier une étape d'un processus à un petit modèle, en français et en anglais ; un extrait passe sur la [fiche La Boucle](https://ingevision.cloud/?p=boucle).
- **Tables publiques.** [La Boucle, version anglaise de 4 minutes](https://montage.ingevision.cloud/la-boucle-en/) · [SuMo 2.0, refonte VR (4 clips)](https://montage.ingevision.cloud/sumo2-0/)
- **Vitesse de rendu.** Sur le portable de l'auteur (32 threads), un banc de 600 images en rend 951 par minute avec 12 navigateurs en parallèle, sans gain au-delà de 12.
- **Outils.** Python 3, Node.js, Playwright, Chrome, edge-tts, ffmpeg, SVG et GSAP. La table en ligne est un serveur Python sans dépendance, dans un conteneur Docker sur un VPS.

## Limites

- Le code est privé : ce dépôt ne s'installe pas et ne s'exécute pas.
- L'outil tourne sur la machine de l'auteur, piloté par Claude Code ; il n'est pas empaqueté pour d'autres utilisateurs.
- La voix passe par edge-tts, qui appelle un service de synthèse en ligne : sans réseau, pas de narration.
- Filmer une séquence VR demande un casque branché sur la machine.

## Contenu du dépôt

- `README.md`, `README.fr.md` : cette description, en anglais et en français.
- `docs/` : captures réelles de l'outil et diagramme d'architecture.
- `scripts/check_readme.py` et `tests/` : vérifient que les deux README restent alignés (mêmes sections, mêmes images, aucun lien relatif cassé, aucune donnée privée), lancés par [GitHub Actions](.github/workflows/checks.yml).

## Licence

Aucune licence n'est accordée. Textes et images © Anthony Hunt ; le code n'est pas publié.

---

**Anthony Hunt** · [ingevision.cloud](https://ingevision.cloud/?p=mod-tournage) · [LinkedIn](https://www.linkedin.com/in/anthony-hunt-3948a9196) · [GitHub](https://github.com/anthohunt)
