# ECRA course pages

Information-only pages for the courses listed in the ECRA iOS app. The app's
Courses screen links here, not to the arabianchild.org shop. App Review
(Guideline 3.1.1, Nov 2026) treats a link to a purchase flow as selling.

## Layout

| Path | What it is |
|---|---|
| `data/courses.json` | One entry per course and language. **Edit this.** |
| `data/site.json` | Landing texts, category names, UI labels (EN/AR). |
| `tools/build.py` | Builds `../courses/`. Python 3, no install needed. |
| `tools/style.css` | Shared styles, inlined into every page. |
| `tools/seed-from-app.py` | Adds courses that are new in the app's `coursesViewModel.swift`. Never overwrites edits. |
| `../courses/` | Output, served by GitHub Pages. Never edit it by hand. |

This folder sits in the `ecra_redirect` repo (GitHub Pages, `ecra-app.site`).
It starts with `_`, so Pages does not publish it.

Output URLs:
- `https://ecra-app.site/courses/`: landing page with all courses and an EN/AR switch (`?lang=ar` forces Arabic).
- `https://ecra-app.site/courses/<slug>/`: one page per course. The slug is the last part of the old shop URL, e.g. `/courses/learnproar/`. The app builds this from `courseInfoBaseURL` in `ECRA/ViewModel/coursesViewModel.swift`.

## Workflow

```sh
cd "ecra_redirect/_course-pages"
python3 tools/seed-from-app.py /Users/noori/apps/ECRA  # only when the app's course list changes
python3 tools/build.py                      # lists entries that still have no details
```

Then commit and push the repo. GitHub Pages publishes `courses/`.

## Fields in `courses.json`

`title`, `summary`, `image` and `category` come from the app. Fill in the rest. Empty fields are hidden on the page.

- `audience`, `topics`, `outcomes`: lists of short lines
- `format`, `duration`, `certificate`, `accreditation`: one line each

## Rules (the build enforces them)

No prices, currency, "buy", "add to cart", "subscription", discounts, promo
codes, or links to `/shop/`, `/cart` or `/checkout`, in English or Arabic.
The build stops and names the course if it finds one.
