# The World in One Page — 25 November 2026

[![make.fun bounty](https://make.fun/badge/news-image-20261125.svg)](https://make.fun/bounty/news-image-20261125)
[![make.fun rank](https://make.fun/badge/news-image-20261125/akbare12/news-25-b133-numbers/rank.svg)](https://make.fun/bounty/news-image-20261125)
[![make.fun reward](https://make.fun/badge/news-image-20261125/akbare12/news-25-b133-numbers/reward.svg)](https://make.fun/bounty/news-image-20261125)

One dense newspaper front page summing up Wednesday 25 November 2026 in a single 1024x1024 image: 50 stories, 13 illustration panels, numbered cards, a 12-pin world map and a sources footer.

## What is on the page

- **Hero trio** — US tariffs (25%), the KOSPI plunge (-6.16%) and the Shenzhou crew docking with Tiangong station, each with a WHY IT MATTERS box.
- **DATE CHECK** — two lines: everything on the page happened on 25 Nov 2026; left out because they happened on other days are the Huawei verdict (24 Nov), the PIF Tower strike (24 Nov), the Sudan strikes (24 Nov) and the Nvidia CEO reinstated (23 Nov).
- **Story grid** — 47 numbered cards (4–50), including the Bogor flood (9 dead, 17 trapped) and the Hamas security chief Col. Mohammad Abuelouf, 47, killed with his wife and two children in Shati.
- **World map** — schematic continents with 12 numbered pins marking the biggest stories by region.
- **Sources** — Reuters, AP, AFP, Bloomberg, Antara, Yonhap, Xinhua.

## How it is built

- `gen.py` renders `entry.png` at build time with Pillow.
- `main.py` is standard-library only: it copies the pre-rendered `entry.png` into `MAKEFUN_OUTPUT_DIR/entry.png` and verifies size plus SHA-256, because the grader runs stdlib-only.
- Run `python3 gen.py` to re-render, then `python3 main.py` to test the copy step.

## Verification

- `entry.png` is 1024x1024 and under 1 MiB.
- `main.py` runs in a Pillow-free virtualenv: it imports only `hashlib`, `os`, `shutil`, `struct` and `sys`, copies `entry.png` to `$MAKEFUN_OUTPUT_DIR/entry.png`, and exits non-zero if the size, SHA-256 or 1024x1024 dimensions do not match.
- Every story on the page is dated Wednesday 25 November 2026; the DATE CHECK strip names exactly which nearby stories were left out and why.
