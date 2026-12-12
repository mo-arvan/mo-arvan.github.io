#!/usr/bin/env python3
import datetime
import json
import re
import sys
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BIB = ROOT / "_bibliography" / "papers.bib"
NEWS = ROOT / "_news"
SOCIALS = ROOT / "_data" / "socials.yml"
DROP = {"month", "abstract", "issn", "isbn", "keywords", "copyright", "collection", "series", "editor", "address", "language"}
UA = {"User-Agent": "al-folio-orcid-sync/1.0"}


def get(url, accept="application/json"):
    req = urllib.request.Request(url, headers={**UA, "Accept": accept})
    return urllib.request.urlopen(req, timeout=60).read().decode()


def norm(text):
    return re.sub(r"[^a-z0-9]", "", re.sub(r"\\[a-z]+|[{}]", "", text.lower()))


def orcid_works(orcid):
    groups = json.loads(get(f"https://pub.orcid.org/v3.0/{orcid}/works"))["group"]
    works = []
    for g in groups:
        s = g["work-summary"][0]
        ids = {i["external-id-type"]: i["external-id-value"] for i in s["external-ids"]["external-id"]}
        if "doi" in ids and "/preprints." not in ids["doi"]:
            works.append({"doi": ids["doi"].lower(), "title": s["title"]["title"]["value"], "type": s["type"]})
    return works


def fetch_bibtex(doi):
    m = re.match(r"10\.18653/v1/(.+)", doi)
    if m:
        return get(f"https://aclanthology.org/{m.group(1)}.bib", "text/plain")
    return get(f"https://doi.org/{doi}", "application/x-bibtex")


def fields(raw):
    body = raw[raw.index(",") + 1 : raw.rindex("}")]
    out, i = {}, 0
    for m in re.finditer(r"(\w+)\s*=\s*", body):
        if m.start() < i:
            continue
        j = m.end()
        if body[j] == '"':
            k = body.index('"', j + 1) + 1
            val = body[j + 1 : k - 1]
        elif body[j] == "{":
            k, depth = j + 1, 1
            while depth:
                depth += {"{": 1, "}": -1}.get(body[k], 0)
                k += 1
            val = body[j + 1 : k - 1]
        else:
            k = j
            while k < len(body) and body[k] not in ",\n":
                k += 1
            val = body[j:k].strip()
        out[m.group(1).lower()] = re.sub(r"\s+", " ", val).strip()
        i = k
    return out


def to_entry(raw, doi):
    kind = re.match(r"@(\w+)", raw.strip()).group(1).lower()
    f = {k: v for k, v in fields(raw).items() if k not in DROP}
    f["doi"] = doi
    f["title"] = f.get("title", "").replace("\\textendash", "--")
    arxiv = re.match(r"10\.48550/arxiv\.(.+)", doi)
    if arxiv:
        kind = "article"
        f["journal"] = f"arXiv preprint arXiv:{arxiv.group(1)}"
        f["arxiv"] = arxiv.group(1)
        f.pop("publisher", None)
    if kind in ("inbook", "incollection", "misc"):
        kind = "inproceedings"
    for k in ("booktitle", "journal"):
        if k in f:
            f[k] = f[k].replace(" \\@ ", " @ ").replace("---", "--").replace("\\texttimes{}", "×")
    first = norm(f.get("author", "x").split(",")[0].split(" and ")[0]) or "x"
    word = next((w for w in norm_words(f["title"]) if len(w) > 3), "paper")
    key = f"{first}-{f.get('year', 'nd')}-{word}"
    lines = ",\n".join(f"  {k:<11} = {{{v}}}" for k, v in f.items())
    return key, f"@{kind}{{{key},\n{lines}\n}}", f


def norm_words(title):
    return [norm(w) for w in title.split()]


def news_item(f, doi, today):
    venue = f.get("journal") or f.get("booktitle") or "a new venue"
    slug = "-".join(norm_words(f["title"])[:6])[:60]
    path = NEWS / f"{today}-{slug}.md"
    text = f"New paper: [{re.sub(r'[{}]', '', f['title'])}](https://doi.org/{doi}) ({re.sub(r'[{}]', '', venue)})."
    path.write_text(f"---\nlayout: post\ndate: {today}\ninline: true\nrelated_posts: false\n---\n\n{text}\n")
    return path


def main():
    orcid = re.search(r"orcid_id:\s*(\S+)", SOCIALS.read_text()).group(1)
    bib = BIB.read_text()
    known_dois = {d.lower() for d in re.findall(r"doi\s*=\s*\{([^}]+)\}", bib, re.I)}
    known_arxiv = set(re.findall(r"arxiv\s*=\s*\{([^}]+)\}", bib, re.I))
    known_titles = {norm(t) for t in re.findall(r"\btitle\s*=\s*\{(.*?)\},?\n", bib, re.S)}
    today = datetime.date.today().isoformat()
    added = []
    for w in orcid_works(orcid):
        ax = re.match(r"10\.48550/arxiv\.(.+)", w["doi"])
        if w["doi"] in known_dois or (ax and ax.group(1) in known_arxiv) or norm(w["title"]) in known_titles:
            continue
        key, entry, f = to_entry(fetch_bibtex(w["doi"]), w["doi"])
        if norm(f["title"]) in known_titles:
            continue
        bib = bib.rstrip() + "\n\n" + entry + "\n"
        known_titles.add(norm(f["title"]))
        if str(f.get("year", "")) >= str(datetime.date.today().year - 1):
            news_item(f, w["doi"], today)
        added.append(f"{key} ({w['doi']})")
    if added:
        BIB.write_text(bib)
    print("\n".join(added) if added else "no new works")
    return 0


if __name__ == "__main__":
    sys.exit(main())
