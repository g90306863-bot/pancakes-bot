import os

ENTRY = (
    "Whisk 200g flour, 2 tsp baking powder, ½ tsp soda, 1 tbsp sugar, "
    "½ tsp salt, 240ml buttermilk (5:6), 1 egg, 30g brown butter; "
    "rest 10 min, fry 180°C, flip when bubbles pop and edges dull, never press."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
