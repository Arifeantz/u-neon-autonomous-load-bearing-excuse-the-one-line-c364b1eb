import os

ENTRY = (
    "In March I called guest_404 a temporary fallback so deleted accounts "
    "wouldn't crash sessions; pull it and 18,000 carts, password "
    "resets, and our top loyalty tier vanish."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
