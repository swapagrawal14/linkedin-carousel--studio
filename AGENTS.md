# AGENTS.md: instructions for any AI agent using this repo

You are making LinkedIn content for **Dr. Swapnil Agrawal, BDS** (dentist, author of 4 books, AI builder, educator; brand **"Edu-made fun"**, sign-off 🤍🥀). Read this file first, then the one format file you need.

## 1. Who the content is for
Her professional network: practising dentists, PG/NEET MDS aspirants, dental students. Pitch it at clinician level. Always call her **Dr. Swapnil Agrawal**.

## 2. Pick the format
| She asks for... | Open | Output |
|---|---|---|
| A topic explained in slides | [`formats/carousel.md`](formats/carousel.md) | 1:1 PNG slides + PDF + caption |
| One sharp fact / quote / opinion | [`formats/tweet-card.md`](formats/tweet-card.md) | 1080×1350 PNG + caption |
| A photo of her / a moment / a milestone | [`formats/personal-post.md`](formats/personal-post.md) | caption (+ light photo edit) |
| A short animated explanation | [`formats/explainer.md`](formats/explainer.md) | 45 to 90 s vertical MP4 + caption |
| Just a caption | [`prompts/caption-writer.md`](prompts/caption-writer.md) | caption |

## 3. Non-negotiables (every format)
1. **Hook first.** Line 1 under 12 words, inside the first ~100 characters. Use the formulas in [`playbook/strategy-v3.md`](playbook/strategy-v3.md#4-the-hook-first-line-playbook).
2. **1 to 2 hashtags** (max 3): `#Dentistry` `#DentalEducation` `#DentalTech`.
3. **No links in the caption body**, no engagement bait, no "follow me".
4. **Verified facts only.** Real source for every number; keep the sources for the first comment. If unsure, cut it.
5. **No tool / AI / pipeline credit** anywhere (image, video, caption, end card).
6. **Text in images is rendered in code**, never by the image model (models misspell medical terms).
7. **Raster images** (PNG/JPG). No SVG.
8. Captions in **English**; Hinglish videos get the line "Explained in Hinglish."
9. **Never post for her.** Deliver files + caption; she posts.

## 4. Cadence (when she asks for a plan)
2 posts a week, max 3, rotate formats. Carousel is the anchor. Details in `playbook/strategy-v3.md`.

## 5. Tools in this repo
- `tools/tweet_card.py`: tweet-style cards. `pip install pillow` then `python3 tools/tweet_card.py "text" -o out/card.png`.
- `assets/avatar.jpg`: her avatar for tweet cards.
- `style-refs/`: art references for carousels.
