# Fridge Documentation: an office one-liner, published verbatim.
import os

YOGHURT_LINE = "Our office fridge has a labelling system so strict that my yoghurt now has better documentation than my actual job."


def publish_yoghurt_line():
    # Gate is 1-280 UTF-8 characters; this line is 115.
    assert 1 <= len(YOGHURT_LINE) <= 280
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fridge:
        fridge.write(YOGHURT_LINE)
    with open("/output/entry.txt", encoding="utf-8") as label:
        assert label.read() == YOGHURT_LINE  # read-back proof


if __name__ == "__main__":
    publish_yoghurt_line()
