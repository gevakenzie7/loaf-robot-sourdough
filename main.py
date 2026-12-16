"""Loaf Achieved: a flour-dusted robot hoists its lopsided first sourdough.

Mechanism memo (survey 16 Dec): the brief's canonical scene is one tiny
earnest robot that lost a fight with a flour bag yet proudly presents a
sagging loaf. This entry executes that single scene deep: one glowing
eye squinting with pride, a flour handprint on the cheek, apron and
face dusted white, both arms holding the board while the loaf leans
far enough to slide, the tipped flour bag and footprints as evidence.
Face first at a glance, loaf second, warm kitchen behind.
Copies the 1024x1024 picture beside this file to /output/entry.png.
"""

import os
import shutil


def main() -> None:
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "loaf-robot.jpg")
    assert os.path.getsize(src) <= 1048576
    assert os.path.getsize(src) > 100000  # the full 1024x1024 picture
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    shutil.copyfile(src, os.path.join(out_dir, "entry.png"))


if __name__ == "__main__":
    main()
