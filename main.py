import os
from pathlib import Path

# One dish, one trick: Lola's adobo, left unstirred so the vinegar
# cooks mellow instead of sharp -- her rule, in her words.
ENTRY = (
    "Lola's chicken adobo: vinegar, soy, bay and peppercorns simmered "
    "sticky-dark, never stirred for 10 minutes or 'the sour gets shy' "
    "— spooned over steaming garlic rice, seconds aren't optional."
)


def main():
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
