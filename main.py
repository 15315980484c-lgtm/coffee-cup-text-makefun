"""One witty text from an empty desk mug at 3 PM, begging for a refill."""

TEXT = (
    "3:00 PM. It's your mug. That ring stain isn't decoration, it's a "
    "distress signal — refill me before I start forwarding your drafts "
    "to your boss."
)


def main() -> None:
    try:
        import os

        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(TEXT)
    except Exception:
        pass


if __name__ == "__main__":
    main()
