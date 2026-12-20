"""Rebuild the "Things I've built" cards on index.html from Zoe's public GitHub repos.

Each card uses the repo's About box on GitHub:
  - description -> the card text
  - website     -> the "Visit it" link (falls back to the repo's GitHub Pages site)
  - topics      -> the two tags at the top (falls back to the main language)
Edit those on GitHub and the site follows on the next run.
"""
import html
import json
import os
import re
import sys
import urllib.request

USER = "zoebaumrind"
# Repos never shown as cards: the profile repo, this portfolio, and I Saw the
# Clips (already featured in the Culture Lab section right below).
SKIP = {USER.lower(), "portfolio", "i-saw-the-clips"}
# Display names for repos whose name doesn't read well on its own. New repos are
# named from the repo name (my-new-thing -> My New Thing).
TITLES = {
    "no-context": "no context!",
    "somewhere-in-2027": "Somewhere in 2027",
    "unfinished-internet": "The Unfinished Internet",
}
# Fallback site links for repos whose About box has no website yet.
WEBSITES = {"no-context": "https://no-context-game.netlify.app/"}
# Tags for repos whose About box has no topics yet (topics win once added).
TAGS = {
    "no-context": ["Party game", "Multiplayer"],
    "somewhere-in-2027": ["Interactive story", "Illustration"],
    "unfinished-internet": ["Digital garden", "Film & culture"],
}
# Button text for the site link (default "Visit it").
LINK_LABELS = {"no-context": "Play it", "somewhere-in-2027": "Explore it"}
START, END = "<!-- PROJECTS:START -->", "<!-- PROJECTS:END -->"
INDENT = " " * 8


def fetch_repos():
    url = f"https://api.github.com/users/{USER}/repos?per_page=100&type=owner&sort=pushed"
    req = urllib.request.Request(url, headers={"Accept": "application/vnd.github+json"})
    token = os.environ.get("GITHUB_TOKEN")
    if token:
        req.add_header("Authorization", f"Bearer {token}")
    with urllib.request.urlopen(req) as resp:
        return json.load(resp)


def title(name):
    return TITLES.get(name.lower()) or name.replace("-", " ").replace("_", " ").title()


def strip_title(desc, name):
    """Drop a leading "Name — " from a description that repeats the card title."""
    desc = (desc or "").strip()
    m = re.match(r"\s*" + re.escape(name) + r"\s*[—–:-]\s*", desc, re.I)
    if m and desc[m.end():]:
        rest = desc[m.end():]
        return rest[0].upper() + rest[1:]
    return desc


def tag_text(topic):
    return topic.replace("-", " ").capitalize()


def card(r):
    e = lambda s: html.escape(s or "", quote=True)
    tags = ([tag_text(t) for t in (r.get("topics") or [])[:2]]
            or TAGS.get(r["name"].lower())
            or ([r["language"]] if r.get("language") else []))
    site = (r.get("homepage") or "").strip()
    slug = r["name"].lower()
    if not site:
        site = WEBSITES.get(slug, "")
    if not site and r.get("has_pages"):
        site = f"https://{USER}.github.io/{r['name']}/"
    lines = [f'<article class="card">']
    if tags:
        lines.append('  <div class="tags">' + "".join(f'<span class="tag">{e(t)}</span>' for t in tags) + "</div>")
    lines.append(f'  <h3 class="display">{e(title(r["name"]))}</h3>')
    desc = strip_title(r.get("description"), title(r["name"]))
    if desc:
        lines.append(f'  <p>{e(desc)}</p>')
    lines.append('  <div class="links">')
    if site:
        lines.append(f'    <a class="more" href="{e(site)}" data-goatcounter-click="play-{slug}" target="_blank" rel="noopener">{LINK_LABELS.get(slug, "Visit it")}</a>')
    lines.append(f'    <a class="more" href="{e(r["html_url"])}" data-goatcounter-click="github-{slug}" target="_blank" rel="noopener">Code</a>')
    lines.append("  </div>")
    lines.append("</article>")
    return "\n".join(INDENT + l for l in lines)


def build(repos):
    keep = [r for r in repos
            if not (r.get("private") or r.get("fork") or r.get("archived"))
            and r["name"].lower() not in SKIP]
    return "\n".join(card(r) for r in keep)


def main(path="index.html"):
    page = open(path, encoding="utf-8").read()
    pattern = re.compile(re.escape(START) + ".*?" + re.escape(END), re.S)
    if not pattern.search(page):
        sys.exit(f"Markers {START} / {END} not found in {path}")
    cards = build(fetch_repos())
    new = pattern.sub(lambda _: f"{START}\n{cards}\n{INDENT}{END}", page)
    if new != page:
        open(path, "w", encoding="utf-8").write(new)
        print(f"{path} updated")
    else:
        print("No changes")


if __name__ == "__main__":
    main(*sys.argv[1:])
