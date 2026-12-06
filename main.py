# One line a reviewer says when they approve a change they never actually read.
import os

LINE = "LGTM \u2014 I didn't read the diff, but the title sounded confident."

def main():
    out = "/output/entry.txt"
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    os.chmod(out, 0o644)

if __name__ == "__main__":
    main()
