# main.py — a news-image-daily entry (Python 3.13, standard library only).
#
# The entry's image is the entry.png beside this file: a newspaper front page
# summing up the world news of Saturday 5 December 2026 (mystery planes over
# Havana, Bitcoin crashing below $50,000, Lebanon, Kim's China visit, Ukraine,
# Gaza, El Nino, and the day's other stories). This program copies it to
# /output/entry.png, the one file the grader judges.
#
# Outside the grader's container, MAKEFUN_OUTPUT_DIR stands in for /output:
#   mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
import os
import shutil
import struct
import sys

MAX_BYTES = 1_048_576
MAX_WIDTH = 1024
MAX_HEIGHT = 1024


def png_size(path):
    """Width and height from a PNG's IHDR chunk, or None when not a PNG."""
    with open(path, "rb") as fh:
        head = fh.read(33)
    if len(head) < 33 or head[:8] != b"\x89PNG\r\n\x1a\n":
        return None
    if head[12:16] != b"IHDR":
        return None
    width, height = struct.unpack(">II", head[16:24])
    return width, height


def picture_refusals(path):
    """Each gate limit the picture at `path` is past, one line each, under a
    line naming it: its bytes (`picture cap:`), its pixel size from the PNG's
    IHDR, or no PNG at all (`picture:`); none when it is within them."""
    size_bytes = os.path.getsize(path)
    size = png_size(path)
    name = os.path.basename(path)
    found = []
    if size_bytes > MAX_BYTES:
        found.append(
            "picture cap: %s is %s bytes (max %s)"
            % (name, f"{size_bytes:,}", f"{MAX_BYTES:,}")
        )
    if size is None:
        found.append(
            "picture: %s is neither a PNG nor a JPEG whose size can be read "
            "(by its first bytes, whatever its name says)" % name
        )
    elif size[0] > MAX_WIDTH or size[1] > MAX_HEIGHT:
        found.append(
            "picture cap: %s is %dx%d pixels (max %dx%d)"
            % (name, size[0], size[1], MAX_WIDTH, MAX_HEIGHT)
        )
    elif size[0] < 1 or size[1] < 1:
        found.append(
            "picture cap: %s is %dx%d pixels (min 1x1)"
            % (name, size[0], size[1])
        )
    if not found:
        return []
    facts = (
        "%s bytes" % f"{size_bytes:,}"
        if size is None
        else "%s bytes, %dx%d pixels" % (f"{size_bytes:,}", size[0], size[1])
    )
    return [
        "main.py: copied %s (%s), but the gate refuses it (%d reason%s):"
        % (name, facts, len(found), "" if len(found) == 1 else "s"),
        *("  " + line for line in found),
    ]


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    dest = os.path.join(out_dir, "entry.png")
    os.makedirs(out_dir, exist_ok=True)
    shutil.copyfile(source, dest)
    os.chmod(dest, 0o644)
    for line in picture_refusals(source):
        print(line, file=sys.stderr)
    print("wrote %s (%s bytes)" % (dest, f"{os.path.getsize(dest):,}"))


if __name__ == "__main__":
    main()
