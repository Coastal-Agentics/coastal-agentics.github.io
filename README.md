# coastal-agentics.github.io

The public website for **Coastal Agentics**, a Savannah, Georgia company. The site designs and tests how AI agents act before they meet the world.

Served by GitHub Pages at <https://coastal-agentics.github.io> from the root of the `main` branch. Review on a local server, or on a preview that is not `main`, before merging. Merging is what updates the live site. Use a merge commit. This change does not alter Pages settings or DNS.

## How this repo fits

This repository is the company site, served at <https://coastal-agentics.github.io/>. [Saltmarsh](https://github.com/Coastal-Agentics/saltmarsh) is the Python robotics library and is not a page on this site. This site does not link out to the other project sites.

## Pages

| Path | Purpose |
| --- | --- |
| `/` | Home: hero loop, what we do, Proof of Work #1 chapters, selected work, beliefs, work with us |
| `/work/` | Selected work |
| `/work/tbd.html` | TBD case study (working name). Concept animation, plus a link to the simulator |
| `/work/tbd-sim/` | The existing browser physics simulation. Estimated parameters, not measured |
| `/proof-of-work/` | Series index for the redesign |
| `/writing/proof-of-work/` | Existing series index, entry pages, and RSS. These URLs stay |
| `/videos/` | Demo reel with sound, plus labeled clips |
| `/about/` | Mission, pillars, principles. No People section, on purpose |

The contact address is <hello@coastalagentics.com>.

## Build

Plain HTML, CSS, and JS. No framework and no trackers. Edit copy in `_src/build.py`, then regenerate:

```sh
python3 _src/build.py
```

`writing/proof-of-work/render.py` still rebuilds the entry pages, `/writing/`, and the feeds. It does not rewrite the v2 homepage. See `writing/proof-of-work/README.md`.

## Links and subpaths

Links to pages and files in this repo are relative, so the site works at `/` and from a subpath (a project-site preview, or a local folder). `404.html` is the exception GitHub Pages forces: it is served at the missing URL, so its home link starts at `/` and then walks upward until it finds `assets/site.js`.

GitHub is an absolute `https://` link because it is not a file in this repo. Canonical and social URLs are absolute too, because crawlers require that. They are not navigation.

## Media

No file is over 50 MB. Clips that were already here are used in place instead of saved a second time:

| Already in the repo | Used for |
| --- | --- |
| `media/reel/reel-v7-720p.mp4` and `reel-v7-poster.jpg` | Reel with sound (81 s) |
| `media/reel/reel-v7-hero-720p.mp4` and `.webm` | Homepage hero, silent loop |
| `media/tbd-stair-hop.mp4` and its poster | TBD case study |
| `media/sim/*.mp4`, `.webm`, posters | Videos page |
| `media/pow/1-the-walks-held.jpg` | Proof of Work card |
| `media/pow/3-introducing-ca-mark01.jpg` | Proof of Work #3 card |
| `media/pow/3-ca-mark01-hero-roll.jpg`, `3-ca-mark01-fold-closeup.jpg`, `3-ca-mark01-sim-hover.jpg` | Proof of Work #3 stills |
| `media/pow/4-g1-bartender.jpg` | Proof of Work #4 card |
| `media/pow/4-g1-bartender-*.jpg`, `4-g1-bartender-nominal.*`, `4-g1-bartender-pour-sequence.*` | Proof of Work #4 stills and clips |

New cuts added for the redesign: `media/hero-loop.mp4`, `media/hero-loop.webm`, `media/hero-loop-phone.mp4`, `media/hero-poster.jpg`, trimmed `media/sim/*-loop.*` loops, `media/work/waypoint.mp4`, and `media/work/spot.mp4`.

Every clip is labeled trained, pretrained, scripted, or concept. The TBD film is a concept animation, keyframed in Blender, not a physics simulation.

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
