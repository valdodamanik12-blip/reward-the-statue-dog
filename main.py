import os

LINE = (
    "update: i did NOT open the treat bag. i have sat beside it for six "
    "whole minutes like a statue of self-control. come home and reward the statue."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
