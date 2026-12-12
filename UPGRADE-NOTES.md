# al-folio v0.16 to v1.0 upgrade notes

Branch `upgrade-al-folio-v1`, merge base 8815d40f, upstream/main merged.

## Owner customizations (inventory)

Content and config (kept as-is):
- `_config.yml`: name, contact_note, description, footer_text, keywords, icon, url/baseurl, last_updated true, og/schema on, goatcounter mo-arvan, blog_name/description blank, giscus block, disqus blank, external_sources commented out, newsletter (Buttondown moarvan), display_tags/categories empty, scholar names, large `exclude:` list for demo content.
- `_data/*` (citations, coauthors, cv, repositories, socials), `_pages/*` (about, cv, personal, teaching), `_news/*`, `_posts/*` (incl. 2026-11-22 fire post with `math: false`), `_posts_draft/*`, `_bibliography/*.bib`, `assets/{img,pdf,json}`.
- `.github/workflows/deploy.yml`: Ruby 3.3 pin.

Theme customizations (local overrides in the old layout):
- `_includes/header.liquid`: search button shows only the magnifier icon (no "ctrl k").
- `_includes/newsletter.liquid`: Buttondown form action (`site.newsletter.buttondown_username`) and input name `email`, instead of Loops.
- `_includes/scripts.liquid`: MathJax skipped when `page.math == false`; GoatCounter script when `site.goatcounter`.
- `assets/css/main.scss`: `$grey-color: #606060` and `@use "custom"`; `_sass/_custom.scss`: dark-mode pink theme color, blockquote style.

## Log
