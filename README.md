# SITI

The website of *Kelakuan Pengguna Ai!!*, a book of 62 short Indonesian stories about SITI, an AI agent who works too hard, and the people
who give it orders. It is one page, `index.html`, with no build step.

- **Site:** https://siti.situs.id
- **Locally:** http://localhost/for-fun/siti/

The page remembers which stories you opened in the browser (`localStorage`). The last story stays locked until 5 others are open.

## The book text is not here

This repo has only the page and its pictures. The page looks for the text in `ai/naskah.md`, and works without it. The book itself is in
[lucu](../lucu). Do not add the text here, because the repo is public.

## Files

| Path | What it is |
|---|---|
| `index.html` | The whole page: markup, styles, code and story list |
| `img/` | Cover and character pictures |
| `ai/story-cover/`, `ai/section-cover/` | Small covers, made by the script below |
| `tools/make_images.py` | Makes the small covers from the full-size ones in `../lucu/ai` (needs Pillow) |

```bash
python3 tools/make_images.py
```

A push to `main` publishes the whole folder to GitHub Pages.
