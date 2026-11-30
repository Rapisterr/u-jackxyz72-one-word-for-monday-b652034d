#!/usr/bin/env python3
"""One Word for Monday — the entry is a single word: Sparkday.

Sparkday reads as a weekday name, is brisk rather than gloomy, and slides
into any sentence where Monday would go: "on Sparkday", "Sparkday morning",
"Happy Sparkday!" One word, no pitch, no explanation — just the word itself.
"""

import os

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write("Sparkday")

print("Sparkday")
