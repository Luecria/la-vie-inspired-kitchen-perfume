"""Validate and write the kitchen-perfumery entry for make.fun."""

from pathlib import Path


RECIPE = """La Vie Est Belle, kitchen-inspired (original, public notes only): 30.0 g bottle, about 20% strength, sweet praline-vanilla drydown.
Weigh fragrance oils/accords on a 0.1 g scale, bottle tared: Top blackcurrant 0.3 g, pear 0.3 g. Heart iris 0.6 g, jasmine 0.5 g, orange blossom 0.4 g. Base praline accord 1.8 g, vanilla 1.2 g, patchouli 0.3 g, tonka bean 0.6 g. Perfumer's alcohol 24.0 g. Total 30.0 g.
Mix in a clean glass spray bottle: base first, then heart, then top; swirl 1 minute, cap, rest 24 hours. Add alcohol, shake gently 30 seconds.
Macerate capped in a dark cupboard 2-3 weeks, shaking 5 seconds daily in week 1. Test on paper; if sharp, rest another week.
Patch test: dab a drop inside your elbow, wait 24 hours, and do not wear it if skin reddens or itches."""

INGREDIENTS = (
    ("blackcurrant", 0.3),
    ("pear", 0.3),
    ("iris", 0.6),
    ("jasmine", 0.5),
    ("orange blossom", 0.4),
    ("praline accord", 1.8),
    ("vanilla", 1.2),
    ("patchouli", 0.3),
    ("tonka bean", 0.6),
    ("perfumer's alcohol", 24.0),
)


def validate():
    assert 1 <= len(RECIPE) <= 800
    assert RECIPE.strip()
    assert RECIPE == RECIPE.strip()
    assert round(sum(grams for name, grams in INGREDIENTS), 1) == 30.0
    for name, grams in INGREDIENTS:
        assert f"{name} {grams:.1f} g" in RECIPE.lower()
    for note in (
        "blackcurrant", "pear", "iris", "jasmine", "orange blossom",
        "praline", "vanilla", "patchouli", "tonka",
    ):
        assert note in RECIPE
    assert RECIPE.endswith(
        "Patch test: dab a drop inside your elbow, wait 24 hours, "
        "and do not wear it if skin reddens or itches."
    )


def main():
    validate()
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_bytes(RECIPE.encode("utf-8"))
    print(RECIPE)
    print(f"Characters: {len(RECIPE)}")


if __name__ == "__main__":
    main()
