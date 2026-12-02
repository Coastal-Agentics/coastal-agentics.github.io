# coastal-agentics.github.io

The public website for **Coastal Agentics**, a Savannah, Georgia company. The site designs and tests how AI agents act before they meet the world.

Served by GitHub Pages at <https://coastal-agentics.github.io> from the root of the `main` branch. Review on a local server, or on a preview that is not `main`, before merging. Merging is what updates the live site. Use a merge commit. This change does not alter Pages settings or DNS.

## How the repos fit

Coastal Agentics has four public repos. They all live in the [Coastal-Agentics](https://github.com/Coastal-Agentics) GitHub org, and their sites are served together under one host.

```mermaid
flowchart LR
    site["coastal-agentics.github.io<br/>company site at /"]
    nyborgs["nyborgs<br/>Nyborgs landing page at /nyborgs/"]
    arena["arena<br/>Rust engine + games, web viewer, Customizer at /arena/"]
    saltmarsh["saltmarsh<br/>Python robotics library"]
    site --> nyborgs
    site --> arena
    site --> saltmarsh
    nyborgs -- "play and customize" --> arena
    arena -. "coastal-arena wheel (planned)" .-> saltmarsh
```

| Repo | What it is | Where it is served |
| --- | --- | --- |
| [coastal-agentics.github.io](https://github.com/Coastal-Agentics/coastal-agentics.github.io) | This company site | <https://coastal-agentics.github.io/> |
| [nyborgs](https://github.com/Coastal-Agentics/nyborgs) | Nyborgs landing page | <https://coastal-agentics.github.io/nyborgs/> |
| [arena](https://github.com/Coastal-Agentics/arena) | Arena engine, games, web viewer, TBD physics sim | <https://coastal-agentics.github.io/arena/> |
| [saltmarsh](https://github.com/Coastal-Agentics/saltmarsh) | Python robotics library | repository only |

"Saltmarsh" means only the Python robotics library. The engine is the Arena engine, and it lives in `arena`.

## Pages

| Path | Purpose |
| --- | --- |
| `/` | Home: hero loop, what we do, Proof of Work #1 chapters, selected work, beliefs, work with us |
| `/work/` | Selected work |
| `/work/tbd.html` | TBD case study (working name). Concept animation, then the browser physics sim |
| `/proof-of-work/` | Series index for the redesign |
| `/writing/proof-of-work/` | Existing series index, entry pages, and RSS. These URLs stay |
| `/videos/` | Demo reel with sound, plus labeled clips |
| `/about/` | Mission, pillars, principles. No People section, on purpose |
| `/arena/play/`, `/arena/tbd/`, `/nyborgs/` | Other repos on this host. Linked with absolute URLs |

The "Email us" control is a placeholder (`Email us · address to come`). There is no public address yet.

## Build

Plain HTML, CSS, and JS. No framework and no trackers. Edit copy in `_src/build.py`, then regenerate:

```sh
python3 _src/build.py
```

`writing/proof-of-work/render.py` still rebuilds the entry pages, `/writing/`, and the feeds. It does not rewrite the v2 homepage. See `writing/proof-of-work/README.md`.

## Links and subpaths

Links to pages and files in this repo are relative, so the site works at `/` and from a subpath (a project-site preview, or a local folder). `404.html` is the exception GitHub Pages forces: it is served at the missing URL, so its home link starts at `/` and then walks upward until it finds `assets/site.js`.

Arena, Nyborgs, and GitHub are absolute `https://` links because they are not files in this repo. Canonical and social URLs are absolute too, because crawlers require that. They are not navigation.

## Media

No file is over 50 MB. Clips that were already here are used in place instead of saved a second time:

| Already in the repo | Used for |
| --- | --- |
| `media/reel/coastal-reel.mp4` and its poster | Reel with sound |
| `media/tbd-stair-hop.mp4` and its poster, `media/tbd-sim.jpg` | TBD case study |
| `media/sim/*.mp4`, `.webm`, posters | Videos page |
| `media/pow/1-the-walks-held.jpg` | Proof of Work card |

New cuts added for the redesign: `media/hero-loop.mp4`, `media/hero-loop.webm`, `media/hero-loop-phone.mp4`, `media/hero-poster.jpg`, trimmed `media/sim/*-loop.*` loops, `media/work/waypoint.mp4`, `media/work/spot.mp4`, and `media/img/nyborg-app.png`.

Every clip is labeled trained, pretrained, scripted, or concept. The TBD film is a concept animation, keyframed in Blender, not a physics simulation. The browser sim uses estimated parameters.

## Local preview

```sh
python3 -m http.server 8000
# open http://localhost:8000
# static full-page layout: add ?capture
```

To check a subpath, serve the parent directory so this folder is not at `/`.

## Principles

- The robot's public name is TBD.
- Simulation labels stay honest. A pretrained or scripted clip is not labeled as trained here.
- No trackers, no external fonts, no external requests except outbound links.
- Palette, from the logo: C `#436A95`, A `#5F88B7`, overlap `#34557B`, page `#F5F7F9`, text `#1F3147`.
