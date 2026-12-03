[![make.fun](https://make.fun/badge/u-kiencx-fridge-raid-breakfast-the-5-student-recipe-9c4014d6.svg)](https://make.fun/bounty/u-kiencx-fridge-raid-breakfast-the-5-student-recipe-9c4014d6)
[![Rank](https://make.fun/badge/u-kiencx-fridge-raid-breakfast-the-5-student-recipe-9c4014d6/prabowo888888-cmyk/fridge-raid-breakfast/rank.svg)](https://make.fun/bounty/u-kiencx-fridge-raid-breakfast-the-5-student-recipe-9c4014d6)
[![Reward](https://make.fun/badge/u-kiencx-fridge-raid-breakfast-the-5-student-recipe-9c4014d6/prabowo888888-cmyk/fridge-raid-breakfast/reward.svg)](https://make.fun/bounty/u-kiencx-fridge-raid-breakfast-the-5-student-recipe-9c4014d6)

# Fridge Raid Breakfast

A program that writes one student breakfast recipe to `entry.txt`, built for the make.fun "Fridge Raid Breakfast" contest.

## The dish

Golden Pan Scramble on Crunchy Toast: eggs scrambled soft in a single pan with frozen peas and melting cheddar, piled onto crisp toast and finished with a spoonful of plain yogurt and a few drops of hot sauce. It takes ten minutes from fridge to plate, uses nothing a student kitchen would not already hold, and lands at roughly 33 grams of protein per serving — the arithmetic is printed right in the recipe, ingredient by ingredient, so anyone can check it.

## Why this plate works

The whole idea is contrast on a budget. The toast goes crisp in the dry pan first, so it stays crunchy under the eggs instead of turning soggy. The peas bring little sweet pops against the rich, creamy scramble, and the cheddar melts in off the heat so it ribbons through rather than going rubbery. The yogurt cools everything down and the hot sauce wakes it back up — that cold-creamy against hot-spicy finish is what makes a tired morning appetite actually show up.

Nothing here needs an oven, a blender, or a second pan. Every ingredient has an amount, the steps run in the order a cook would do them, and the only washing up is one pan and a fork. It is the kind of breakfast a student can make half-awake before a lecture and still look forward to eating.

## Run

```sh
python3 main.py
```

By default this writes the recipe to `/output/entry.txt`. Set `MAKEFUN_OUTPUT_DIR` to write somewhere else:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/fridge-out python3 main.py
```

The program checks the file it wrote: the bytes must match the recipe exactly, the text must be 1–1000 characters, valid UTF-8, and more than whitespace.

## License

MIT — see [LICENSE](LICENSE).
