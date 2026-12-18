"""Smart fridge group-chat message."""

MESSAGE = (
    "Family update: this is the fourth 2 AM door opening, "
    "and even the leftovers are asking if everything is okay."
)


def main():
    print(MESSAGE)
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(MESSAGE + "\n")
    except OSError:
        pass


if __name__ == "__main__":
    main()
