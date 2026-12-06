#!/usr/bin/env python3
"""One-time seed: copy the app's course list into data/courses.json.

Reads ECRA/ViewModel/coursesViewModel.swift and writes one entry per course.
Existing entries in data/courses.json are kept as they are (matched by
slug + lang), so re-running only adds courses that are new in the app.

Usage: python3 tools/seed-from-app.py [path/to/ECRA repo]   (default /Users/noori/apps/ECRA)
"""
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
BASE = os.path.dirname(HERE)
APP_REPO = sys.argv[1] if len(sys.argv) > 1 else "/Users/noori/apps/ECRA"
SRC = os.path.join(APP_REPO, "ECRA", "ViewModel", "coursesViewModel.swift")
OUT = os.path.join(BASE, "data", "courses.json")
STR = r'"((?:[^"\\]|\\.)*)"'


def uncomment(src):
    src = re.sub(r"/\*.*?\*/", "", src, flags=re.S)
    return "\n".join(l for l in src.split("\n") if not l.lstrip().startswith("//"))


def lit(s):
    return s.replace('\\"', '"').replace("\\n", "\n").strip()


src = uncomment(open(SRC, encoding="utf-8").read())
src = src[src.index("let courses: [Course]"):]
pattern = (r'Course\(\s*title:\s*' + STR + r',\s*imageURL:\s*URL\(string:\s*' + STR + r'\s*\)!,'
           r'\s*description:\s*' + STR + r'.*?catagory:\s*\.(\w+).*?websiteURL:\s*URL\(string:\s*' + STR +
           r'\s*\)!,\s*language:\s*\.(\w+)')

existing = json.load(open(OUT, encoding="utf-8")) if os.path.exists(OUT) else []
have = {(c["slug"], c["lang"]) for c in existing}
added = 0
for m in re.finditer(pattern, src, re.S):
    title, image, desc, cat, url, lang = (lit(g) for g in m.groups())
    slug = url.rstrip("/").rsplit("/", 1)[-1]
    if (slug, lang) in have:
        continue
    have.add((slug, lang))
    if "/wp-admin/" in image or not re.search(r"\.(jpe?g|png|webp|gif)(\?|$)", image, re.I):
        image = ""
    existing.append({
        "slug": slug, "lang": lang, "category": cat,
        "title": title.replace("LeanPro", "LearnPro"), "image": image, "summary": desc,
        # Fill these in by hand. Empty fields are hidden on the page.
        "audience": [], "topics": [], "outcomes": [],
        "format": "", "duration": "", "accreditation": "", "certificate": "",
    })
    added += 1

os.makedirs(os.path.dirname(OUT), exist_ok=True)
json.dump(existing, open(OUT, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
open(OUT, "a").write("\n")
print(f"seed: +{added} new, {len(existing)} total -> {os.path.relpath(OUT, BASE)}")
