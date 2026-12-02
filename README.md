**English** · [Français](README.fr.md)

# mod tournage

**An extension for Claude Code that turns a script into a narrated demo video, filmed on the real application or animated, then reviewed on a shared online page.**

[![checks](https://github.com/anthohunt/shooting-mod-showcase/actions/workflows/checks.yml/badge.svg)](https://github.com/anthohunt/shooting-mod-showcase/actions/workflows/checks.yml) · **[▶ Live review page](https://montage.ingevision.cloud/la-boucle-en/)**: a 4-minute English video, its script and reviewers' comments.

> Showcase repository: the code of the extension is private. This README describes it; the captures below are taken from the tool in use.

![The online editing table in use: an animated explainer, clips of a VR game, a timestamped comment and a comment on the script](docs/demo.webp)

<details><summary>French version</summary>

![La table de montage en ligne en usage : une vidéo animée, des clips d'un jeu VR, un commentaire horodaté et un commentaire sur le script](docs/demo.fr.webp)

</details>

*The online editing table in use; French interface, English captions.*

"Mod" here means a set of Claude Code commands, skills and agents. "Editing table" is the tool's review page: the clips end to end, the script alongside, and comments.

## Why

A demo video means writing a text, recording it, filming the application at the right pace, then editing it together, and doing it again for each version of the software. The extension hands these steps to agents. The author keeps the decisions: they approve the script, watch the video and comment on it.

## How it is used

- **Script.** `/tournage <demo>` opens the project and Claude writes the script, sequence by sequence. A title ending in "· filmée" (filmed) is shot on the application; the others are animated.
- **Voice first.** Each sequence is read in a single edge-tts take, which sets the pace of the pictures. Pauses come from punctuation (about 1 s between sentences, 0.35 s on a comma) and from what the picture needs; a pause longer than 3.5 s is not applied, an alert is raised instead.
- **One agent per sequence.** It films the application (web in Chrome, or a VR headset) or renders an SVG and GSAP animation frame by frame.
- **Audit.** Each clip, then the assembled video, is checked for jumps, frozen shots, empty frames and silences before the author sees it.
- **Editing table.** A comment marked "to do" sends only that sequence back to its agent. Versions V1, V2… keep their script and comments.
- **Online review.** One address per demo. Reviewers type a name, no account needed; their comments come back into the local table.

## Architecture

![mod tournage architecture: you approve the script; the lead session gives one agent per sequence; the voice sets the pace, the agent films or animates, the audit approves the clip for the editing table; the table is published online on a VPS, reviewers comment there and the comments are brought back](docs/architecture.svg)

<details><summary>French version</summary>

![Architecture du mod tournage : vous validez le scénario ; la session chef confie une séquence par agent ; la voix donne le rythme, l'agent filme ou anime, l'audit valide le clip pour la table de montage ; la table est mise en ligne sur un VPS, les relecteurs y commentent et les commentaires sont rapatriés](docs/architecture.fr.svg)

</details>

## Status

- **In use since October 2026.** Built while making a 16-sequence demo of SuMo, a supply-chain game on the web and in VR (7:16, private review page).
- **Videos made with it.** A presentation of La Boucle, the author's method for handing one step of a process to a small model, in French and English; an excerpt plays on the [La Boucle page](https://ingevision.cloud/en/?p=boucle).
- **Public review pages.** [La Boucle, 4-minute English version](https://montage.ingevision.cloud/la-boucle-en/) · [SuMo 2.0, VR redesign (4 clips)](https://montage.ingevision.cloud/sumo2-0/)
- **Rendering speed.** On the author's 32-thread laptop, a 600-frame benchmark renders 951 frames per minute with 12 browsers in parallel, with no gain beyond 12.
- **Stack.** Python 3, Node.js, Playwright, Chrome, edge-tts, ffmpeg, SVG and GSAP. The online table is a Python server with no dependencies, in a Docker container on a VPS.

## Limits

- The code is private: this repository cannot be installed or run.
- It runs on the author's machine, driven by Claude Code; it is not packaged for other users.
- The voice uses edge-tts, which calls an online speech service: no network, no narration.
- Filming VR sequences needs a headset connected to the machine.

## Repository contents

- `README.md`, `README.fr.md`: this description, in English and French.
- `docs/`: real captures of the tool and the architecture diagram.
- `scripts/check_readme.py` and `tests/`: checks that both READMEs stay in step (same sections, same images, no broken relative link, no private data), run by [GitHub Actions](.github/workflows/checks.yml).

## License

No license is granted. The text and images are © Anthony Hunt; the code is not published.

---

**Anthony Hunt** · [ingevision.cloud](https://ingevision.cloud/en/?p=mod-tournage) · [LinkedIn](https://www.linkedin.com/in/anthony-hunt-3948a9196) · [GitHub](https://github.com/anthohunt)
