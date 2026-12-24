#!/usr/bin/env python3.13
# One-line cheeseburger: ingredients checked before serving.

LINE = (
    "Toasted bun, smashed beef patty salted on the grill, American cheese "
    "melted over diced onion, pickles, ketchup, mustard, wrapped tight and eaten hot."
)
SERVING_LIMIT = 160
ESSENTIALS = {"bun", "cheese", "mustard"}


def taste_test(recipe: str) -> bool:
    words = {chunk.strip(",.").lower() for chunk in recipe.split()}
    checks = [
        len(recipe) <= SERVING_LIMIT,
        ESSENTIALS.issubset(words),
        "\n" not in recipe,
        recipe[:1] != " " and recipe[-1:] != " ",
        "  " not in recipe and recipe.endswith("."),
    ]
    return all(checks)


def main() -> None:
    if not taste_test(LINE):
        raise SystemExit("recipe failed the taste test")
    print(LINE)


if __name__ == "__main__":
    main()
