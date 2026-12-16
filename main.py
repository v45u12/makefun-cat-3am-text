"""One-line entry for make.fun: cat 3 A.M. text."""
import os

LINE = "I sat on your face to confirm you're alive. You are. Now open the door you closed because I scratched it."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
