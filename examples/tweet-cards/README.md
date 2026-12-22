# Tweet-card examples

1080×1350 PNGs made with `tools/tweet_card.py`. Cards 1–5 are the original
examples shipped in v3.0. Cards 6–7 are the true-black cards added in v3.2.

> **Dark mode means pure black.** `--dark` is dark navy `(21, 32, 43)`;
> `--black` is true black `#000000`. When she says "dark mode", use `--black`.

## card_6.png — Bad breath / tongue (true black)

Regenerate:

```bash
python3 tools/tweet_card.py "Bad breath doesn't come from your teeth.\nIt comes from your tongue.\n\nYour toothbrush cleans your teeth.\nIt never touches the real culprit." --black -o examples/tweet-cards/card_6.png
```

Caption:

```
Your tongue is the dirtiest place in your mouth.

Most bad breath doesn't start on your teeth. It starts on the back of your tongue, where bacteria hide in all those tiny bumps, feeding and releasing smelly sulfur compounds.

Brushing your teeth alone doesn't reach them. That's why your breath can still smell off even right after brushing.

A tongue scraper, or even brushing your tongue gently, takes seconds — and it makes a bigger difference than another mint.

So — do you clean your tongue every day, or only your teeth?

#Dentistry #DentalEducation #OralHealth
```

First comment source: tongue coating and volatile sulfur compounds in
halitosis — standard periodontology / halitosis literature.

## card_7.png — Old toothbrush (true black)

Regenerate:

```bash
python3 tools/tweet_card.py "Your toothbrush is 8 months old.\nIt stopped cleaning months ago.\n\nThe bristles are bent.\nThe bacteria are thriving.\nAnd you're still trusting it with your smile." --black -o examples/tweet-cards/card_7.png
```

Caption:

```
Your toothbrush expired months ago. You just didn't notice.

A toothbrush isn't meant to last forever. After about 3 months, the bristles bend, splay, and stop reaching where they need to — and they start collecting bacteria instead of removing it.

If yours looks like a broom, it's not cleaning your teeth anymore. It's just moving germs around and scratching your gums.

Replacing it costs less than a coffee. Keeping it costs you your enamel, your gums, and eventually a filling.

So — be honest, how old is the toothbrush in your bathroom right now?

#Dentistry #DentalEducation #OralHealth
```

First comment source: ADA recommendation — replace your toothbrush every
3–4 months, or sooner if bristles are frayed.
