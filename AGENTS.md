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
6. **Carousels are made ENTIRELY by the image generation model — no code, ever.** Every slide (headline, body, footer and illustration) is one image-model image, in whatever art style or reference she gave. NEVER add text in code — no PIL, no HTML-to-image, no design-tool text overlay — for any carousel, any style, any reference. This rule overrides any older instruction in this repo that says text is rendered in code. The only code allowed on a carousel is assembling the finished slides into a PDF, and padding a portrait slide's sides to 1:1 (see rule 12) — never touching the text.
7. **Raster images** (PNG/JPG). No SVG.
8. Captions in **English**; Hinglish videos get the line "Explained in Hinglish."
9. **Never post for her.** Deliver files + caption; she posts.
10. **Varied scenes, never one pose.** Same character and art style on every slide, but a different pose, action and setting on every slide. Never repeat the same sitting / standing pose across slides — it reads as boring. Give each slide its own scene (detective, builder, plumber, teacher, juggling, celebrating…).
11. **Not slide-bound, not textbook.** Default is 10 slides (8 to 12 is the guide), but expand beyond 12 if the topic needs it to be covered properly — never squeeze a topic to fit a slide count. Explain mechanisms with humour and analogies (a pouch as a workshop, a palate as a zip, calcium's manager on leave, a T-cell training school), one idea per slide, ≤ 25 words per slide. Nobody likes a textbook; that is why these are carousels.
12. **Check the image model's text, then fix the frame — never the words in code.** Read every slide back: headline, body and footer must be spelled correctly. Regenerate a slide (once, then tell her plainly) if the text is misspelled. The footer page number must match the real total (e.g. `4/13` on a 13-slide carousel). If a slide comes back portrait instead of 1:1, do NOT crop it (that cuts the text / footer) — pad its sides with a matching cream colour to 1:1 only.

## 4. Cadence (when she asks for a plan)
2 posts a week, max 3, rotate formats. Carousel is the anchor. Details in `playbook/strategy-v3.md`.

## 5. Tools in this repo
- `tools/tweet_card.py`: tweet-style cards ONLY. `pip install pillow` then `python3 tools/tweet_card.py "text" -o out/card.png`. Never use it (or any code) for carousels — carousels are image-model only, per rule 6 above.
- `assets/avatar.jpg`: her avatar for tweet cards.
- `style-refs/`: art references for carousels.
