"""Compose the houseplant's yearly appraisal of the person who owns it.

The entry is a single appraisal line: three specific, witnessed failures
of care (optics over watering, guests over routine, absence without
cover) scored in flat corporate language, closing with the verdict a
manager would dread from a subordinate who survived anyway.
"""

import os
import shutil

REVIEW = (
    "Overall: Needs Improvement. Misted my leaves for photos, watered me "
    "only when guests came, then holidayed two weeks with no delegate "
    "\u2014 I'm alive, but I won't be your reference."
)


def main() -> None:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    # Clear only the contents; the output directory itself may be a mount.
    for name in os.listdir(output_dir):
        path = os.path.join(output_dir, name)
        if os.path.isdir(path) and not os.path.islink(path):
            shutil.rmtree(path)
        else:
            os.remove(path)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(REVIEW + "\n")


if __name__ == "__main__":
    main()
