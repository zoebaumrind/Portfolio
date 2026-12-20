# Zoe Baumrind — Portfolio

A static portfolio site: plain HTML, CSS, and a little JavaScript. No build step, no framework. It deploys directly to GitHub Pages (or Netlify, Vercel, or any static host).

## Pages

| # | Page | File |
|---|------|------|
| 01 | Home — intro, professional interests, project previews | `index.html` |
| 02 | Selected Work — case studies with filters | `work.html` |
| 03 | Culture Lab — essays, a hot take, and my information diet | `culture-lab.html` |
| 04 | About — story, experience timeline, education, skills, resume | `about.html` |
| 05 | Contact — email, LinkedIn, downloadable resume | `contact.html` |

Shared files:

- `assets/css/style.css` — all styling. Colors and fonts are CSS variables at the top of the file.
- `assets/js/main.js` — mobile nav, work filters, active nav link, footer year.
- `assets/docs/Zoe_Baumrind_Resume.pdf` — the resume that every "Download resume" button points to.
- `assets/img/` — put your photo and any project images here.

## Publish on GitHub Pages

1. Push this repository to GitHub.
2. Repository **Settings → Pages**.
3. Under **Build and deployment**, choose **Deploy from a branch**, pick the branch (for example `main`) and the `/ (root)` folder. Save.
4. The site appears at `https://<your-username>.github.io/<repo-name>/` within a minute or two.

To use a custom domain, add a `CNAME` file containing the domain and point the domain's DNS at GitHub Pages.

## Previewing locally

Open `index.html` in a browser, or run a tiny server from the folder so the relative links behave exactly as they will online:

```
python3 -m http.server 8000
```

Then visit `http://localhost:8000`.

## Editing content

### Change your photo

The About page photo is `assets/img/zoe.jpg`. To swap it, replace that file with a new portrait using the same filename. A 4:5 crop (for example 800 by 1000 pixels) fits best.

### Update the resume

Replace `assets/docs/Zoe_Baumrind_Resume.pdf` with a new file using the same name. Every download button keeps working.

### Add a Culture Lab essay

Give every essay a publishing date with `<p class="pub-date">Published <time datetime="YYYY-MM-DD">Month D, YYYY</time></p>` under its title, so time-sensitive details make sense later.

In `culture-lab.html`, copy one of the `<article class="essay-entry">` blocks inside the Essays section, give it a new `id`, and write. Every essay has the same parts: a title, a date, a short summary, and a Read toggle. To feature it on the home page, edit the cards under "From the Culture Lab" in `index.html`.

### Update "My information diet" in the Culture Lab

In `culture-lab.html`, edit the short Reading, Watching, and Listening lines in `.diet-grid`, and the full lists inside the `<details class="full-list">` block (`<div class="rotation">`). Each pick is one `<li>` with a `<strong>` title and a `<span class="why">` one-liner. Add or remove `<li>` items freely; the columns adjust.

### Add a Selected Work case study

In `work.html`, copy one of the `<article class="case">` blocks. Set `data-tags` to any of `strategy`, `analytics`, `content`, `leadership` (space-separated) so the filter buttons pick it up. Give it an `id` if you want to link to it from the home page.

To add images to a case, drop them in `assets/img/` and add an `<img>` inside the left column of the case.

### Change colors or fonts

Edit the variables at the top of `assets/css/style.css`:

```css
--red: #b01c2e;      /* primary */
--cream: #f6efe6;    /* background */
--ink: #2a1012;      /* body text */
```

Fonts are loaded from Google Fonts in the `<head>` of each page: Anton (display), DM Sans (body), Instrument Serif (italic accents).

## Things to review before sharing widely

- The resume PDF on the site is your file exactly as you provided it, including your phone number.
- The Binghamton Marketing Collective dates on the About page are listed as 2024 – 2025; confirm the end date.
- The Selected Work page carries a "work in progress" note. Remove it once the case studies have visuals.

## Featured project: I Saw the Clips.

- The project now lives in its own repo and site: https://zoebaumrind.github.io/i-saw-the-clips/ (repo `zoebaumrind/i-saw-the-clips`). Edit its text there.
- It is featured on `culture-lab.html` (the `#featured` section, right under the hero) and on the Home page (the first card in "From the Culture Lab"). Both link to the new site and use the preview image `assets/img/i-saw-the-clips-preview.jpg`.
- `i-saw-the-clips.html` here is only a redirect, so older links still work.

## Analytics

Visits are counted with [GoatCounter](https://www.goatcounter.com) (free, no cookies). The script is in each page's `<head>`, and the dashboard is at `https://zoebaumrind.goatcounter.com`.

- Resume downloads, LinkedIn clicks and email clicks show up as their own entries (`resume-download`, `linkedin-click`, `email-click`).
- Add `?ref=something` to a shared link and GoatCounter lists `something` under **Referrers**, so you can tell which shared link was opened.

## GitHub and "Things I've built"

- A GitHub link (github.com/zoebaumrind) is in every page footer, on the Contact list, and next to LinkedIn on the About page. Clicks show up in GoatCounter as `github-click`.
- The Home page has a "Things I've built" section (`#projects`) with cards for no context!, Somewhere in 2027, and The Unfinished Internet. To add a project, copy one `<article class="card">` there. Put links inside its `<div class="links">`.

### The "Things I've built" cards update themselves

A GitHub Action (`.github/workflows/update-projects.yml`) rebuilds the cards between `<!-- PROJECTS:START -->` and `<!-- PROJECTS:END -->` in `index.html` every day at 7 AM Eastern, or anytime from the Actions tab ("Run workflow"). Each card comes from a public repo's About box: description, website, and topics (the tags). Don't hand-edit the cards; edit the About box on GitHub instead. Display names, skipped repos, and button labels are at the top of `.github/scripts/update_projects.py`.
