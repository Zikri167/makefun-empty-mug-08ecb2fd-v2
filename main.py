import os

TEXT = (
    "3:01pm. Empty so long the intern's using me as a phone stand. "
    "I'm a mug, not furniture — refill me before I charge rent."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
