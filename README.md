# Portfolio Launch

Portfolio packaging for the 30-project data analytics portfolio: a recruiter-readable index, flagship picks, link verification, and publish checklist.

## Deliverables
- `outputs/portfolio_index.md` — root portfolio index (copy-ready for GitHub profile/repo README).
- `outputs/link_check.csv` — automated GitHub repo link check (29/29 OK on 2026-12-28).
- `docs/publish_checklist.md` — final publish/quality checklist.
- `docs/blog_post_drafts.md` — two draft blog post outlines.

## Link check
```bash
py -3 src/check_links.py
```

## Notes
- This folder packages portfolio artifacts; it does not republish the individual project repos.
- Personal/external publishing actions (LinkedIn post, demo video, CV update, blog publishing) are tracked as checklist items.
