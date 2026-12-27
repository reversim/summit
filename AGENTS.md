# AGENTS.md

Guidance for AI coding agents that work in this repository.
`CLAUDE.md` is a symlink to this file. Edit `AGENTS.md` only.

## What this is

The source of <https://summit.reversim.com>, the archive site for Reversim Summit.
The site links to each year's website, photos, and YouTube playlist.

It is a Jekyll site with the [Minimal Mistakes](https://mmistakes.github.io/minimal-mistakes/) theme.
The theme is loaded as a `remote_theme`, pinned in `_config.yml`.
There are no custom layouts or CSS. All content is Markdown.
The only site-wide JavaScript is `assets/js/webmcp.js` (see "Agent discovery").

## Layout

- `_pages/home.md`: the main page (`/`). One section per year, newest first.
- `_pages/<year>.md`: the detail page for one year (`/<year>`).
- `_pages/media.md`: press, blog, and social links (`/media/`).
- `_pages/explore.md`: examples and charts made from the talk wiki (`/explore/`).
- `_pages/developers.md`: the data API, MCP servers, WebMCP, and skill docs (`/developers/`).
- `_pages/contact.md` and `_pages/404.md`: the contact page (`/contact/`) and the page for missing URLs.
- `_data/navigation.yml`: the top menu.
- `_config.yml`: site settings, author links, footer links.
- `assets/images/`: screenshots for the year pages.

## Add a new year

1. Add a section at the top of the year list in `_pages/home.md`. Copy the format of the previous year.
2. Create `_pages/<year>.md`. Copy the previous year's page and update the links.
   Give the page its own `description`, with the Hebrew name "כנס רברסים <year>". Search engines show it.
   Keep the `Talk transcripts` link only if `_transcripts/<year>/` exists.
3. Add the images to `assets/images/`. Use these names:
   - `<year>-team.<ext>`
   - `<year>-sponsors.<ext>`
   - `<year>-agenda-d1.<ext>` and `<year>-agenda-d2.<ext>`
4. Add a text version of each image to `_image_text/<image-stem>.md`. Example: `_image_text/2025-team.md` for `2025-team.png`.
   Transcribe only the visible text. Do not guess. Mark unclear text with `[?]`.
   Copy the format of an existing file of the same kind (agenda, team, or sponsors).

Year pages use `layout: single`. The home page and the media page use `layout: splash`.
Start the headings in `_pages/` at `##`. The page title is the only first-level heading.
The `splash` layout does not show the title, so the home page and the media page start with one `#` heading.

## Run locally

```sh
bundle install
bundle exec jekyll serve
```

Jekyll does not reload `_config.yml`. Restart the server after you change it.
`Gemfile.lock` and `_site/` are ignored by git. Do not commit them.

## Agent-readable output (llms.txt)

The deploy job generates Markdown files for AI agents. Do not commit them.

- `/llms.txt`: an index of the site in the llmstxt.org format.
- `/llms-full.txt`: the text of all pages in one file.
- A Markdown copy of each page. The URL is the page URL plus `.md`. Example: `/2025.md`.
  The home page is `/index.html.md` (alias `/index.md`).
  The media page is `/media/index.html.md` (alias `/media.md`).

`scripts/gen_llms.py` makes these files from `_pages/*.md`. It uses only the Python 3 standard library.
It reads the base URL from `url` in `_config.yml`.
The script inserts the text of `_image_text/<image-stem>.md` after each matching image link.
Only the Markdown copies get this text. The HTML pages do not change.
Jekyll does not publish `_image_text/`, because the folder name starts with `_`.
The script finds new year pages by itself. Do not edit the script when you add a year.
The workflow runs the script after the Jekyll build.
The `scripts` folder is in the `exclude` list of `_config.yml`, so Jekyll does not publish it.

### Talk transcripts

`_transcripts/<year>/<NN>-<video_id>.md` holds one machine transcript per talk video.
`NN` is the position of the video in the year's YouTube playlist at the time of the first publication.
The file name is the public URL. Do not renumber published files. Give a video that comes later the next free number.
Each file starts with `# <title>` and the lines `- Speaker:` and `- YouTube:`.
The script copies the files to `/transcripts/<year>/` without change.
It also writes `/transcripts/index.md` and `/transcripts/<year>/index.md`, and adds links in `llms.txt`.
Each year page has a `* [Talk transcripts](/transcripts/<year>/)` link in its link list.
In the `.md` copies, the script changes this link to `/transcripts/<year>/index.md`.

`scripts/gen_transcript_pages.py` makes the HTML pages for people. The workflow runs it BEFORE the Jekyll build.
It gives each page its own `description` from `_wiki/talks.jsonl` or from the page text. Without it, the theme uses the
site description on every page, and search engines treat the pages as duplicates.
`scripts/gen_llms.py` adds `<lastmod>` to `sitemap.xml` from the git dates of the source files (`add_lastmod`).
It writes Jekyll pages into `transcripts/` (ignored by git, do not commit):
`/transcripts/`, `/transcripts/<year>/`, and `/transcripts/<year>/<NN>-<video_id>/`.
A talk page embeds the YouTube video. A click on a timestamp plays the video from that time (small inline script).

### Old URLs

`scripts/moved_urls.json` maps the old path of each renamed or removed transcript or wiki page to its current path.
`gen_llms.py` writes a redirect page (HTML and `.md`) at each old path. GitHub Pages cannot send a 301.
When you must rename or remove a published page, commit the change, then run:

```sh
python3 scripts/moved_urls.py --update   # finds talks with the same video in the git history
python3 scripts/moved_urls.py --check
```

Add the other entries by hand: a replaced video, or a merged speaker. The deploy job stops if an entry is missing.

### Talk wiki

`_wiki/` is an LLM-written wiki over the transcripts, in the "LLM wiki" pattern (Karpathy).
This section is its schema.

- Raw sources: `_transcripts/`. The wiki never changes them.
- `_wiki/data/`: what the LLM extracted. `talks/<year>/<stem>.json` (one per talk), `topics.json` (topic list
  and tag-to-topic map), `synth/` (topic and year pages), `log.jsonl`. Committed. Not published.
- `_wiki/*.md` and `_wiki/talks.jsonl`: the pages. `render` writes them from `data/`. Do not edit them by hand.
- `scripts/gen_llms.py` publishes the pages at `/wiki/` and adds a "Talk wiki" section to `llms.txt`.
- `scripts/gen_transcript_pages.py` also makes HTML versions for people, at the same path without `.md`
  (`/wiki/topics/<slug>/`). It writes them into `wiki/` (ignored by git), before the Jekyll build.

`scripts/build_wiki.py` has four stages: `ingest`, `topics`, `synth`, `render`.
All stages except `render` call Gemini and need `GEMINI_API_KEY`. The deploy job does not run it.
Run it by hand and commit `_wiki/`.

To add a new year after its transcripts are in `_transcripts/<year>/`:

```sh
uv run --with google-genai python3 scripts/build_wiki.py ingest --years <year>
uv run --with google-genai python3 scripts/build_wiki.py topics     # maps only the new tags
rm -r _wiki/data/synth/topics                                         # topic pages must include the new talks
uv run --with google-genai python3 scripts/build_wiki.py synth
python3 scripts/build_wiki.py render
```

`_wiki/talks.jsonl` is a public data contract. The podcast site (`../podcast`, www.reversim.com) reads it
to link summit talks to their transcript and wiki pages, by the `youtube` URL. Do not rename or remove its
fields (`id`, `year`, `title`, `speaker`, `youtube`, `wiki`, `transcript`, and the others). Adding fields is safe.
`llms.txt`, the skill, and the Explore page link to the podcast (its llms.txt and MCP server).

Talk pages call the speaker "the speaker" and do not name other people. Speaker names come only from the
transcript header. Keep it so: transcripts misspell names.

### Explore page

`_pages/explore.md` (`/explore/`) shows examples of what people and agents can do with the archive.
Its charts are inline SVG in `_includes/explore/*.html`. `scripts/gen_explore_charts.py` makes them from
`_wiki/talks.jsonl` (stdlib only). Run it after `build_wiki.py render` and commit the output.
The numbers and quotes in the page text are real results. Check them again when the data changes.
This page is an exception to the Markdown-only rule: it has a `<style>` block and includes.
In the `.md` copy, `gen_llms.py` removes the style and replaces each chart with its data table.

### Agent skill

`skills/transcriptions/SKILL.md` is a skill file for agents that use the site. It tells them how to find, read, and cite talks.
The script publishes it at the same path and links it from `llms.txt`.
The folder is in the `exclude` list of `_config.yml`, because Jekyll must not render it.
`npx skills add reversim/summit` installs it from this repo.
Update it when you change the URL layout or the transcript format.

### Agent discovery

- `/.well-known/agent-skills/index.json`: the skill index. `gen_llms.py` makes it from the skill file, with its digest.
- `/.well-known/ard.json` and `/.well-known/ai-catalog.json`: the catalog of the skill, the data, and the MCP servers.
  Both come from `_agent/ard.json`. Only `specVersion` is different.
- `/wiki/llms.txt` and `/transcripts/llms.txt`: `gen_llms.py` writes them with the same links as the root `llms.txt`.
- `/feeds/talks.schema.jsonl` and `/schemamap.xml`: the talks as schema.org objects, from `_wiki/talks.jsonl`.
  `gen_llms.py` also adds the `schemamap:` line to `robots.txt`.
- `/openapi.json`: the OpenAPI file of the static data API. The source is `_agent/openapi.json`.
  Update it when the fields of `talks.jsonl` or `search.json` change.
- `/auth.md`: tells agents that no login is necessary. The source is `_agent/auth.md`.
- "When to use this site" in `llms.txt`: the text is `WHEN_TO_USE` in `gen_llms.py`.
- `_includes/head/custom.html`: adds `<link rel="alternate" type="text/markdown">` to each page.
  On the home page it also adds the Organization JSON-LD, from `_config.yml` (`social.links`, `author.email`).
  Generated pages set `markdown_url` in their front matter. Pages in `_pages/` use the URL plus `.md`.
  A new page in `_pages/` with a permalink that ends in `/` needs an alias in `gen_llms.py` (as `developers.md` has).
- `assets/js/webmcp.js`: read-only WebMCP tools for browser agents. It reads `/wiki/talks.jsonl` and
  `/transcripts/search.json`. Update it when their format changes. It supports the current draft
  (`window.toolManager`) and the older API (`document.modelContext`). Keep each tool a plain literal:
  scanners read the code without running it.

Do not link to `https://summit2026.reversim.com/mcp`. The 2026 site moved to GitHub Pages and its MCP server is switched off
(`MCP_ENABLED` in the `rs26` repo).

`mcp/` is the MCP server for the talks of all years (a Cloudflare Worker, live at `https://summit-mcp.reversim.com/mcp`). See `mcp/README.md` for the tests, the deploy, and the
MCP Registry. The Pages workflow does not deploy it. Deploy it again after `_wiki/talks.jsonl` changes.

Do not publish an A2A agent card or OAuth metadata: the site has no agent endpoint and no login.
GitHub Pages cannot send different content for `Accept: text/markdown`.

### Run the scripts locally

To run them locally, build the site first:

```sh
python3 scripts/gen_transcript_pages.py
bundle exec jekyll build
python3 scripts/gen_llms.py --out _site
```

The script stops with an error if `_site` does not exist.
Do not edit the generated files. Edit `_pages/*.md` and run the script again.

## Deploy

A push to `main` builds and deploys the site to GitHub Pages
(`.github/workflows/jekyll-gh-pages.yml`).
There are no tests and no lint. The job stops if an old URL has no redirect (see "Old URLs"). A push to `main` is a production release.

## Conventions

- Keep the content in Markdown. Inline HTML is used only for YouTube `<iframe>` embeds and `<br/>`.
- Use root-relative paths for internal links and images (`/2025`, `/assets/images/...`).
- Do not change the theme version or the skin unless the user asks.
