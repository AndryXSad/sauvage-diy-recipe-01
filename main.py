"""Sauvage at Home: One DIY Recipe.

A tiny program that writes one short DIY recipe recreating the Dior
Sauvage scent at home from its public notes. The recipe text is written
to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt when set).
Standard library only.
"""

import os

RECIPE = """Sauvage at Home \u2014 DIY Eau de Toilette (inspired-by, not the commercial formula)

CONCENTRATE (10 mL amber bottle): Calabrian bergamot oil 40 drops; lavender oil 30 drops; Sichuan pepper oil 6 drops; star anise oil 8 drops; ambroxan 0.2 g; vanilla absolute 10 drops. Add perfumer's alcohol to 10 mL.

ORDER: dissolve the ambroxan in the alcohol first, then add bergamot (top), pepper, lavender, star anise (heart), and vanilla (base). Swirl gently.

MACERATE: seal and rest 14 days in a cool, dark place, shaking once a day.

DILUTE: mix 3 mL concentrate with 17 mL perfumer's alcohol for 20 mL eau de toilette at 15% fragrance. Rest 48 hours before wearing.

SAFETY: patch-test one diluted drop on the inner forearm, wait 24 hours. Alcohol is flammable: no flame, mix by an open window. Bergamot is phototoxic: avoid strong sun after applying. Store capped, cool and dark, away from children."""


def main() -> None:
    text = RECIPE.strip() + "\n"
    if not (1 <= len(text.rstrip("\n")) <= 1000):
        raise SystemExit("entry text must be 1 to 1000 characters")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(text)
    except (PermissionError, OSError):
        # Local runs without a writable /output: fall back to ./output.
        os.makedirs("output", exist_ok=True)
        path = os.path.join("output", "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(text)
    print(f"wrote {path} ({len(text.rstrip(chr(10)))} chars)")


if __name__ == "__main__":
    main()
