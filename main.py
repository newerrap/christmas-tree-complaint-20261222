import os
import stat

LINE = (
    "I held your star crooked and kept your lights lit for three weeks, watered twice, "
    "bumped by every gift under me, and the cat gets a stocking while I get the wood chipper."
)


def main():
    out_path = os.environ.get("ENTRY_OUT", "/output/entry.txt")
    out_dir = os.path.dirname(out_path)
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
    elif not os.environ.get("ENTRY_OUT"):
        os.makedirs("/output", exist_ok=True)

    with open(out_path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")

    os.chmod(out_path, 0o644)


if __name__ == "__main__":
    main()
