"""The mosquito files its report: curtain, ankle, room service."""

import os

BITE_LINE = (
    "3 a.m. behind your bedroom curtain: I bit your dangling "
    "ankle, the room service you left out."
)
TOP = 100


def buzz_check(line):
    assert 1 <= len(line) <= TOP, len(line)
    assert "\n" not in line, "one buzz, one line"
    assert "3 a.m." in line and "ankle" in line, "time and bite named"
    assert "curtain" in line, "the hiding place is named too"


def land():
    buzz_check(BITE_LINE)
    perch = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(perch, exist_ok=True)
    spot = os.path.join(perch, "entry.txt")
    with open(spot, "w", encoding="utf-8") as wing:
        wing.write(BITE_LINE)


if __name__ == "__main__":
    land()
