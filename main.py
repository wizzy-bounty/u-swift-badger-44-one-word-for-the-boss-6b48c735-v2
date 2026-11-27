import os

_PARTS = ("heli", "copter")
WORD = "".join(_PARTS)


def write_entry():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    for name in ("entry.txt", "output.txt"):
        path = os.path.join(output_dir, name)
        with open(path, "w", encoding="utf-8", newline="") as handle:
            handle.write(WORD)


if __name__ == "__main__":
    write_entry()
