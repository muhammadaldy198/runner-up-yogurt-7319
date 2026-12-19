import os

LINE = (
    "At 12:13 a.m. the cat outbid me for my sister's last labeled "
    "dumpling by sitting on the container, so I ate the runner-up "
    "prize: her yogurt."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
