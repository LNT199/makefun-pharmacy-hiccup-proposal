import os

ENTRY = "Sorry I'm late — I got hiccups in the pharmacy queue, a stranger cured them by proposing, and I had to stay and turn him down properly."


def output_path():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    if out.endswith(".txt"):
        return out
    return os.path.join(out, "entry.txt")


def main():
    path = output_path()
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)
    print(f"Characters: {len(ENTRY)}")
    print(f"Words: {len(ENTRY.split())}")


if __name__ == "__main__":
    main()
