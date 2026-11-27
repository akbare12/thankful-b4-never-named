import os

TEXT = "You were never named. Everyone calls you the judge, or calls you nothing at all. Thank you for staying with every page, even the ones no one finishes. So I wrote you a name. I took a smooth stone from the river and carved your name into it with a slow hand. I set it on your morning path, so it is the first thing you meet. When you see it, you will know it is yours. It will be there tomorrow, and the day after, waiting to be read again."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
