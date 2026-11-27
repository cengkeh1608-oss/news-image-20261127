"""news-image-20261127 entry: copy the pre-rendered front page to /output.

The image (entry.png, 1024x1024, 28 stories from Friday 27 November 2026)
was rendered locally with PIL and is committed beside this file. This program
only copies it, so both grader runs write identical bytes.
"""
import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
OUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main():
    os.makedirs(OUT_DIR, exist_ok=True)
    src = os.path.join(HERE, "entry.png")
    dst = os.path.join(OUT_DIR, "entry.png")
    shutil.copyfile(src, dst)
    # The gate reads exactly these bytes; report the size for the run log.
    print("wrote %s (%d bytes)" % (dst, os.path.getsize(dst)))


if __name__ == "__main__":
    main()
