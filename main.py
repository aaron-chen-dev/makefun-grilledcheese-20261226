"""Entry for make.fun's "One-Line Recipe for the Perfect Grilled Cheese Sandwich".

Writes the chosen one-line recipe (198 characters, gate is 200) to entry.txt
in the output directory (/output in the grader, MAKEFUN_OUTPUT_DIR locally)
and prints it too. Deterministic: no model or network calls.
"""

import os

LINE = (
    "Spread 1 tsp butter outside two potato bread slices, fill with an American "
    "slice and 40g cheddar, cook on low 3 minutes, scatter 10g cheddar in the pan, "
    "flip onto it for 2 lacy cheese-skirt minutes."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
