import os

LINE = "I'm not broken; I reboot at 9:47 every night because after 6 years facing your wall, it's the only 40 seconds you ever look at me, touch me, and beg."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
