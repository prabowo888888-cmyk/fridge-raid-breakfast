#!/usr/bin/env python3
"""Fridge Raid Breakfast entry: a 10-minute, high-protein student breakfast.

Writes one recipe to $MAKEFUN_OUTPUT_DIR/entry.txt.
Standard library only, no network, deterministic.
"""

import os

ENTRY = """Golden Pan Scramble on Crunchy Toast
10 minutes · ~33 g protein · 1 pan, 1 hob

Ingredients (1 serving):
- 2 eggs
- 1 slice bread
- 100 g plain yogurt
- 20 g grated cheddar
- 80 g frozen peas
- 1 tsp oil
- Salt, pepper and hot sauce to taste

1. Toast the bread in the dry pan until golden and crisp, then set aside.
2. Heat the oil on medium, add the peas and cook for 2 minutes until hot.
3. Beat the eggs with salt and plenty of pepper, pour into the pan and stir gently until just set and creamy.
4. Off the heat, fold in the cheddar until it melts into ribbons.
5. Spoon the eggs onto the toast, dollop over the yogurt and finish with a few drops of hot sauce.

Protein per serving: eggs ~12 g + yogurt ~10 g + cheddar ~5 g + bread ~4 g + peas ~2 g = ~33 g. Crispy toast, creamy eggs, sweet peas, hot-sauce kick - cheap, filling, done before your first lecture."""


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")

    data = ENTRY.encode("utf-8")
    with open(path, "wb") as f:
        f.write(data)

    # Guard on disk: the written bytes must match exactly and the text
    # must be 1-1000 characters, valid UTF-8, not only whitespace.
    written = open(path, "rb").read()
    assert written == data, "entry.txt bytes do not match the entry"
    text = written.decode("utf-8")
    assert 1 <= len(text) <= 1000, "entry must be 1-1000 characters"
    assert text.strip(), "entry must not be only whitespace"
    assert os.path.getsize(path) == len(data), "entry.txt size mismatch"
    print(f"Wrote {path} ({len(text)} chars, {len(written)} bytes)")


if __name__ == "__main__":
    main()
