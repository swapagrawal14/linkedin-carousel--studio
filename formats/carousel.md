# 🎠 Carousel (PDF document post)

Her best format: BSSO 320, Dental Indices 264, Nerve Injury 168, Endo Surgery 102 reactions.

## Recipe
Use the full system prompt in [`prompts/carousel-studio-system-prompt.md`](../prompts/carousel-studio-system-prompt.md). In short:
1. **8 to 12 slides by default, 1:1, one idea per slide, ≤ 25 words each.** Expand beyond 12 if the topic needs it to be covered properly — never squeeze a topic to fit a slide count.
2. Slide 1 = the hook (under 10 words, aimed at "you") + swipe cue.
3. Slide 2 = textbook vs reality.
4. Second-to-last = cheat sheet. Last = save line + a genuine either/or question.
5. **Every slide is made ENTIRELY by the image generation model — headline, body, footer and illustration in one image, in whatever art style or reference she gave.** NEVER add text in code (no PIL, no HTML-to-image, no design-tool overlay). This overrides any older instruction in this repo that says text is rendered in code. Read every slide back and check the spelling; regenerate a slide if its text is misspelled. The footer must say the real total (e.g. `4/13`).
6. **Same character and style, different scene every slide.** A different pose, action and setting per slide — never the same sitting / standing pose repeated. Make it funny and visual, with humour and analogies, not textbook tone.
7. One PDF, square pages, under 20 MB. If a slide comes back portrait, pad its sides with a matching cream colour to 1:1 — never crop it, and never touch its text.
8. Caption per [`playbook/strategy-v3.md`](../playbook/strategy-v3.md): hook first, 1 to 2 hashtags, no links, no bait.

Style references live in [`style-refs/`](../style-refs/).
