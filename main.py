import os

# Lost keys are relatable, but a keys' union is the fresh twist.
# "Refused to work" gives the setup a tight, boss-safe punchline.
# At 76 characters the line is easy to say out loud in one breath.
ENTRY = "Sorry I'm late, my keys unionized overnight and refused to work before nine."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
