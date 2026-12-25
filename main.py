import os

LINE = (
    "★★★★★ for the fridge light — the only spotlight his 2026 earned: "
    "2 a.m., socks, shredded cheese by the handful."
)


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        pass
    print(LINE)


if __name__ == "__main__":
    main()
