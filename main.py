"""One Packet, One Genius Upgrade: write one sentence (<=180 chars) to /output/entry.txt."""

import os

ENTRY = (
    "Fry 2 sliced shallots in 1 tbsp oil till amber-crisp; sizzle hot "
    "drained noodles & seasoning in the fragrant oil with 1 tsp sweet "
    "kecap manis till glossy, crackling, caramel-sweet."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 180, len(ENTRY)
    assert ENTRY.endswith(".") and ENTRY.count(".") == 1
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
