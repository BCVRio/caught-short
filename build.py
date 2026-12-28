#!/usr/bin/env python3
"""Build loo.bcvr.io from the one shared app source.

src/app.template.html holds BOTH editions. Lines are shared unless they sit under a marker line:
  %%festive   the following lines are only in the Festive Edition
  %%standard  the following lines are only in the standard edition
  %%both      back to shared lines
So a fix made in the shared lines reaches both editions.

editions.json decides which edition is at the site root on a given day (London time): the last
entry whose "from" date has arrived wins. Both editions are always published at /standard/ and
/festive/ as well.

  python3 build.py [out_dir] [--date YYYY-MM-DD] [--live festive|standard]
"""
import argparse, datetime, json, pathlib, shutil
from zoneinfo import ZoneInfo

ROOT = pathlib.Path(__file__).resolve().parent
EDITIONS = ("standard", "festive")

def render(edition):
    out, mode = [], "both"
    for line in (ROOT / "src/app.template.html").read_text(encoding="utf-8").split("\n"):
        if line in ("%%festive", "%%standard", "%%both"):
            mode = line[2:]
        elif mode in ("both", edition):
            out.append(line)
    return "\n".join(out)

def live_edition(day):
    entries = json.loads((ROOT / "editions.json").read_text())["schedule"]
    due = [e for e in entries if e["from"] <= day]
    return max(due, key=lambda e: e["from"])["edition"]

def write(edition, dest, root):
    dest.mkdir(parents=True, exist_ok=True)
    html = render(edition)
    if not root:  # keep the side copies out of search results
        html = html.replace('<meta charset="utf-8" />', '<meta charset="utf-8" />\n  <meta name="robots" content="noindex" />', 1)
    (dest / "index.html").write_text(html, encoding="utf-8")
    shutil.copy(ROOT / "src/aframe.min.js", dest / "aframe.min.js")
    shutil.copytree(ROOT / "src/editions" / edition / "assets", dest / "assets", dirs_exist_ok=True)

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("out", nargs="?", default="_site")
    ap.add_argument("--date"); ap.add_argument("--live", choices=EDITIONS)
    a = ap.parse_args()
    day = a.date or datetime.datetime.now(ZoneInfo("Europe/London")).date().isoformat()
    live = a.live or live_edition(day)
    assert live in EDITIONS, live
    out = pathlib.Path(a.out)
    shutil.rmtree(out, ignore_errors=True)
    write(live, out, True)
    for e in EDITIONS:
        write(e, out / e, False)
    for d in ("open", "stats"):
        shutil.copytree(ROOT / d, out / d)
    print(f"{day}: {live} edition is live at the root")

if __name__ == "__main__":
    main()
