#!/usr/bin/env python3
"""Copy the pre-rendered front page (entry.png) into the grader output directory for the news-image-20261125 bounty, NUMBERS variant, account b133.

STDLIB ONLY: this module imports os, shutil, hashlib and sys and nothing else, because the make.fun grader runs in a standard-library-only sandbox where PIL, numpy and every other third-party package are absent, so any third-party import fails the run before a single pixel is copied.
The image itself is rendered at build time by gen.py (Pillow is allowed there, the file is committed to the repo next to this script), and this script only moves bytes that already exist, which keeps the graded run deterministic, fast and independent of any rendering library.
LAYOUT OF THE IMAGE (1024x1024, dense newspaper front page, 50 stories, 13 illustration panels): masthead "THE WORLD IN ONE PAGE" with the dateline WEDNESDAY 25 NOVEMBER 2026 and the strap "50 STORIES - ONE IMAGE" sits at the top of the page above a double rule.
HERO ROW (three large panels, numbers 1-3, each with a WHY IT MATTERS box and a C/R/CL - ALSO tag): 1) TRADE WAR, big figure 25%, US slaps new tariffs on imports, steel, chips and cars; 2) MARKETS, big figure -6.16%, KOSPI plunges in a Seoul selloff led by chip shares with the won sliding; 3) SPACE, big word SHENZHOU, crew docks with Tiangong station for a six-month mission.
DATE CHECK STRIP (two lines, directly under the heroes): line one confirms every story below happened on 25 Nov 2026, and line two lists exactly what was LEFT OUT because it happened on another day, namely the Huawei verdict 24 Nov, the PIF Tower strike 24 Nov, the Sudan strikes 24 Nov and the Nvidia CEO reinstated 23 Nov.
WORLD MAP STRIP (schematic continents with 12 numbered red pins): the pins mark the twelve biggest stories by region, and the strip sits between the DATE CHECK and the story grid so the eye reads heroes, date, map, then stories.
STORY GRID (four columns, 47 numbered cards, numbers 4-50, ten of them mini-scene cards with a small pictogram at least 45px tall and the rest compact text cards, every card carrying a number badge and a literal C/R/CL - ALSO tag): column one runs Bogor flood (9 dead, 17 trapped), the Hamas security chief Col. Mohammad Abuelouf, 47, with his wife and two children in Shati, Kyiv power grid, Gaza aid trucks, Brent, India, China, EU sanctions, UK budget, French strikes, German exports and Australia.
Column two runs the Fed signal, Samsung 2nm chip, yen past 157, Taiwan orders, rupiah near 16,700, Thai tourism, Vietnam orders, Pakistan IMF review, Turkish lira, Mexico nearshoring, Canada inflation and Argentina inflation.
Column three runs the typhoon near the Philippines, Brazil coffee drought, Aramco dividend, Israel cabinet on Gaza, Egypt pound, Nigeria fuel row, Kenya drought appeal, SA power cuts, Chile copper, Peru protests, Colombia peace talks and Spain tourism.
Column four runs the Denmark wind record, Italy budget, Dutch tech exports, Sweden NATO drill, Poland defence spending, SNB rates, Norway oil fund, NZ dollar, Singapore GDP, Malaysia ringgit and Sri Lanka tourism.
FOOTER SOURCES LINE: Reuters, AP, AFP, Bloomberg, Antara, Yonhap, Xinhua, with the note that all 50 stories are dated Wednesday 25 November 2026, which is the single date rule for the whole page.
OUTPUT CONTRACT: the destination is os.path.join(os.environ.get("MAKEFUN_OUTPUT_DIR", "out"), "entry.png"), never a path next to this script, because the grader mounts the repository read-only and writing beside main.py raises PermissionError.
VERIFICATION INSIDE THIS SCRIPT: after copying, the script compares the byte size and the SHA-256 digest of the source and the destination and exits non-zero with a clear message if either differs, so a truncated or partial copy can never pass silently.
EXIT BEHAVIOUR: exit code 0 means entry.png landed intact in the output directory; any missing source file, missing output directory creation failure or digest mismatch exits non-zero.
"""

import hashlib
import os
import shutil
import struct
import sys


def _sha256(path):
    """Return the hex SHA-256 digest of the file at path, read in 1 MiB chunks so memory stays flat even for large images."""
    digest = hashlib.sha256()
    with open(path, "rb") as handle:
        while True:
            chunk = handle.read(1024 * 1024)
            if not chunk:
                break
            digest.update(chunk)
    return digest.hexdigest()


def _source_path():
    """Return the absolute path of entry.png sitting next to this script in the repository, resolved from __file__ so the working directory never matters."""
    here = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(here, "entry.png")


def _dest_path():
    """Return the grader output path, honouring MAKEFUN_OUTPUT_DIR and defaulting to a local out/ directory for manual runs outside the grader sandbox."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    return os.path.join(out_dir, "entry.png")


def _check_png(path):
    """Fail fast unless the file at path is a real 1024x1024 PNG: first eight bytes must be the PNG signature and the IHDR chunk must read 1024 by 1024, otherwise the copy is corrupt or the wrong file."""
    with open(path, "rb") as handle:
        header = handle.read(8)
        ihdr = handle.read(25)
    if header != b"\x89PNG\r\n\x1a\n":
        raise ValueError("not a PNG file: %s" % path)
    if len(ihdr) < 25 or ihdr[4:8] != b"IHDR":
        raise ValueError("PNG missing IHDR chunk: %s" % path)
    width, height = struct.unpack(">II", ihdr[8:16])
    if (width, height) != (1024, 1024):
        raise ValueError("entry.png must be 1024x1024, got %dx%d: %s" % (width, height, path))


def main():
    """Copy entry.png to the output directory, verify size and digest, and report the result on stdout; returns 0 on success and 1 on any failure."""
    src = _source_path()
    dst = _dest_path()
    if not os.path.isfile(src):
        print("error: source entry.png missing: %s" % src, file=sys.stderr)
        return 1
    try:
        _check_png(src)
    except (OSError, ValueError) as exc:
        print("error: source entry.png failed PNG check: %s" % exc, file=sys.stderr)
        return 1
    out_dir = os.path.dirname(dst)
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError as exc:
        print("error: cannot create output directory %s: %s" % (out_dir, exc), file=sys.stderr)
        return 1
    try:
        shutil.copyfile(src, dst)
    except OSError as exc:
        print("error: copy failed %s -> %s: %s" % (src, dst, exc), file=sys.stderr)
        return 1
    try:
        src_size = os.path.getsize(src)
        dst_size = os.path.getsize(dst)
        src_hash = _sha256(src)
        dst_hash = _sha256(dst)
    except OSError as exc:
        print("error: verification read failed: %s" % exc, file=sys.stderr)
        return 1
    if src_size != dst_size:
        print("error: size mismatch after copy: source %d bytes, dest %d bytes" % (src_size, dst_size), file=sys.stderr)
        return 1
    if src_hash != dst_hash:
        print("error: sha256 mismatch after copy: source %s, dest %s" % (src_hash, dst_hash), file=sys.stderr)
        return 1
    print("copied %s -> %s (%d bytes, sha256 %s)" % (src, dst, dst_size, dst_hash))
    return 0


if __name__ == "__main__":
    sys.exit(main())
