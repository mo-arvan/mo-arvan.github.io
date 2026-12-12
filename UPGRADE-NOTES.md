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
- Search icon only: local `_includes/header.liquid` (copy of gem header, "ctrl k" removed).
- Newsletter: local `_includes/newsletter.liquid` (Buttondown) plus three `_includes/plugins/al_newsletter_form_*.liquid` wrappers, because with `al_newsletter` enabled the gem tag would render the Loops form; the gem's newsletter.js still loads.
- MathJax skip: local `_includes/plugins/al_math_scripts.liquid` wraps the gem tag in `unless page.math == false` (also skips tikzjax on such pages).
- GoatCounter: local `_includes/plugins/al_analytics_scripts.liquid` (gem tag plus the GoatCounter script); no native v1 support.
- CSS: local `assets/css/main.scss` (copy of gem entry with `$grey-color: #606060` and `@use "custom"`); `_sass/_custom.scss` unchanged.
- `_config.yml`: demo-content excludes extended for new upstream demo content (rtl and marimo posts, plugins page), plus `test/` and `UPGRADE-NOTES.md`.
- Build: `docker run -v $PWD:/srv/jekyll amirpourmand/al-folio:latest bundle exec jekyll build` exit 0. HTML page list identical to the v0.16.3 build of main.
- Maintenance: after gem bumps run `bundle exec al-folio upgrade overrides audit` to review the stale-override warnings for the local includes above.
