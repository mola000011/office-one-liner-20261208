# The Office One-Liner Open — Fridge Documentation

import os

LINE = 'Our office fridge has a labelling system so strict that my yoghurt now has better documentation than my actual job.'


def main():
    assert 1 <= len(LINE) <= 280
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt","w",encoding="utf-8") as f:
        f.write(LINE)
    with open("/output/entry.txt",encoding="utf-8") as f:
        assert f.read() == LINE


if __name__ == "__main__":
    main()
