<p align="center">
  <img src="assets/banner.png" alt="LinkedIn Content Studio by Dr. Swapnil Agrawal" width="100%">
</p>

<h1 align="center">🌷 LinkedIn Content Studio</h1>

<p align="center">
  <b>One idea in → one scroll-stopping LinkedIn post out.</b><br>
  My personal content kit for dentistry, AI and art, written so <i>any</i> AI agent can pick it up and make outstanding posts.
</p>

<p align="center">
  <img alt="version" src="https://img.shields.io/badge/version-3.2-d6336c?style=flat-square">
  <img alt="formats" src="https://img.shields.io/badge/formats-4-4a1428?style=flat-square">
  <img alt="cadence" src="https://img.shields.io/badge/cadence-2%20posts%2Fweek-ff9fb8?style=flat-square">
  <img alt="hashtags" src="https://img.shields.io/badge/hashtags-1%E2%80%932-ffd1dc?style=flat-square&labelColor=4a1428">
</p>

---

## ✨ The four formats

| | Format | What it is | Guide |
|---|---|---|---|
| 🎠 | **Carousel** | 8 to 12 illustrated 1:1 slides as a PDF (more if the topic needs it). Made **entirely by the image model** — text included, never added in code. My best performer (up to 320 reactions). | [`formats/carousel.md`](formats/carousel.md) |
| 🐦 | **Tweet card** | One sharp line in a clean tweet-style frame with my face. Reads in 3 seconds. | [`formats/tweet-card.md`](formats/tweet-card.md) |
| 🎬 | **Explainer** | 45 to 90 s vertical animation, one clinical idea. | [`formats/explainer.md`](formats/explainer.md) |
| 📸 | **Personal post** | A real photo + a short story. The human behind the content. | [`formats/personal-post.md`](formats/personal-post.md) |

<p align="center">
  <img src="examples/tweet-cards/card_2.png" width="24%" alt="tweet card: cavities">
  <img src="examples/tweet-cards/card_3.png" width="24%" alt="tweet card: spit don't rinse">
  <img src="examples/tweet-cards/card_5.png" width="24%" alt="tweet card: gums and diabetes">
  <img src="style-refs/pink-ink-example.png" width="24%" alt="carousel style: pink ink">
</p>

---

## 🧠 Strategy v3: post less, hook harder

> One sharp carousel beats five forgettable posts.

- 🗓️ **2 posts a week** (max 3), rotating formats. Skip a week rather than post filler.
- 🪝 **The first line is the post.** Under 12 words, visible before "...more", aimed at *you*.
- #️⃣ **1 to 2 hashtags.** `#Dentistry` `#DentalEducation` `#DentalTech`.
- 🚫 **No links in the body, no "tag a friend", no "follow me".**
- 🔬 **Verified facts only.** Every number has a source in the first comment.
- 💬 **Reply to every comment in the first hour.**

Full playbook, with 7 hook formulas and dental examples: [`playbook/strategy-v3.md`](playbook/strategy-v3.md)

---

## 🤖 Give this repo to any agent

1. Point the agent at this repo and tell it to **read [`AGENTS.md`](AGENTS.md) first**.
2. Tell it what you want:
   - `Carousel · Ludwig's angina red flags · pink ink style · 10 slides`
   - `5 tweet cards · clinical pearls for endo`
   - `Caption for this photo from my convocation`
   - `60 s explainer · why avulsed teeth go in milk · Hinglish`
3. It picks the right format guide, follows the rules, and hands back files + a ready-to-paste caption.

Want just a caption? Paste [`prompts/caption-writer.md`](prompts/caption-writer.md) as the system prompt.

---

## 🐦 Make tweet cards in one line

```bash
pip install pillow
python3 tools/tweet_card.py "Spit, don't rinse.\n\nThe fluoride is the point." -o out/card.png
python3 tools/tweet_card.py --file cards.txt --outdir out/      # batch, cards split by ---
python3 tools/tweet_card.py "..." --dark --square                # dark theme, 1080×1080
python3 tools/tweet_card.py "..." --black                         # true black theme (#000000) — this is what "dark mode" means
```
Outputs a 1080×1350 PNG with the Inter font (downloaded once) and my avatar from `assets/`.

---

## 📁 What's inside

```
linkedin-carousel--studio/
├── AGENTS.md                         ← start here (any AI agent)
├── formats/
│   ├── carousel.md
│   ├── tweet-card.md
│   ├── explainer.md
│   └── personal-post.md
├── playbook/
│   ├── strategy-v3.md                ← cadence, hooks, caption shape
│   ├── linkedin-winning-formula.md   ← my 2026 data (v2, superseded)
│   └── Swapnil_LinkedIn_Winning_Formula.pdf
├── prompts/
│   ├── carousel-studio-system-prompt.md
│   └── caption-writer.md
├── tools/
│   └── tweet_card.py
├── assets/                           ← banner + avatar
├── examples/tweet-cards/
└── style-refs/                       ← carousel art references
```

---

## 🗂 Versions
- **v3.2** (Dec 2026): true-black tweet cards — new `--black` theme (`#000000`) in `tools/tweet_card.py`, because "dark mode" means pure black, not dark navy. Two new example cards: bad breath / tongue (`examples/tweet-cards/card_6.png`) and old toothbrush (`examples/tweet-cards/card_7.png`), with captions and sources in `examples/tweet-cards/README.md`.
- **v3.1** (Dec 2026): carousels are made **entirely by the image generation model** — headline, body, footer and illustration in one image, in any art style or reference, never text added in code. Same character, a different pose/scene every slide; expand beyond 12 slides if the topic needs it; humour and analogies, not textbook tone. (Proven on the DiGeorge syndrome carousel: 13 slides.)
- **v3.0** (Dec 2026): four formats, agent-ready `AGENTS.md`, strategy v3 (post less, hook harder, 1 to 2 hashtags), tweet-card generator, caption-writer prompt
- **v2.0** (Oct 2026): winning formula + Carousel Studio prompt

---

<p align="center">
  Made with 🤍🥀 by <b>Dr. Swapnil Agrawal, BDS</b> · <a href="https://github.com/swapagrawal14">@swapagrawal14</a><br>
  <sub>Edu-made fun 🦷 · Dentistry × AI × Art</sub>
</p>
