# 🐦 Tweet card

One sharp line in a clean tweet-style frame, with Dr. Swapnil's face as the avatar. It reads in 3 seconds and screenshots well.

![examples](../examples/tweet-cards/card_5.png)

## Recipe
1. **Pick one idea** that a dentist nods at or a student saves: a myth-buster, a clinical pearl, a "textbook vs clinic" truth, a number from a strong source.
2. **Write it in 15 to 50 words.** Punchy first line, blank line, then 1 to 3 short sentences. End on a line worth quoting.
3. **Fact-check.** Numbers need a real source (Cochrane, guidelines, standard textbooks). Note it for the first comment.
4. **Render:**
   ```bash
   pip install pillow
   python3 tools/tweet_card.py "Most cavities don't hurt until they're deep.\n\nNo pain doesn't mean no problem." -o out/card.png
   # batch: one card per block, blocks separated by a line with ---
   python3 tools/tweet_card.py --file cards.txt --outdir out/
   # options: --dark  --black  --square  --name  --subtitle  --avatar
   ```
5. **Look at the PNG** before delivering: no overflow, text readable on a phone.
6. **Caption:** the hook is a *different* line from the card (don't repeat the card). 80 to 150 words, 1 to 2 hashtags, source in the first comment.

## Rules
- No fake verified tick, no fake likes/retweet counts, no @handle that isn't hers.
- Never put another person's name or face on a card.
- No AI/tool credit.
- Light theme by default (matches LinkedIn's feed); `--dark` is dark navy for variety. **Dark mode means pure black `#000000` — use `--black` for that, never `--dark`.**

## Card ideas bank
- "Enamel can't regrow. Every filling is a patch, not a cure."
- "Spit, don't rinse. The fluoride is the point."
- "Knocked-out tooth? Milk, not water. Minutes matter."
- "No pain is the most misleading symptom in dentistry."
- "Periodontal care is diabetes care."
- "Bad breath doesn't come from your teeth. It comes from your tongue." (true black, `examples/tweet-cards/card_6.png`)
- "Your toothbrush is 8 months old. It stopped cleaning months ago." (true black, `examples/tweet-cards/card_7.png`)
