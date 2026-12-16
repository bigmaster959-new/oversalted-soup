import os

ENTRY = """1. Ladle half the soup (about 1.5 litres) into a jug; cool and freeze it as salty stock for another day.
2. Add 1.2 litres hot water, 150g rinsed red lentils, 1 grated carrot, 1 crushed garlic clove and 1 teaspoon cumin. Simmer 15 minutes, stirring twice, until the lentils collapse and thicken it.
3. Stir in 1 tablespoon lemon juice or vinegar, 1 tablespoon olive oil, 1 teaspoon sugar and black pepper. Taste; if now bland, add reserved soup a ladle at a time. Serve at once.
Why it works: dilution roughly halves the salt in each spoonful, while unsalted lentils restore body and acid and fat soften the rest.
"""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
