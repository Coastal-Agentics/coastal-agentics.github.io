# Reference sites (fetched 2 Dec 2026)

| Site | What to copy | What we did with it |
|---|---|---|
| https://www.figure.ai/ | Separate desktop and mobile hero videos (homepage-01.mp4 / homepage-01-mobile.mp4), muted autoplay playsinline, short nav (6 items), one big line per section | Phone gets its own lighter hero loop; one headline per section |
| https://waymo.com/ | Desktop/mobile video variants, `data-maybe-autoplay` (only autoplay when allowed), prefers-reduced-motion handled, sticky sections, one bold promise up top | Autoplay only when visible and not reduced-motion/Save-Data |
| https://www.skild.ai/ | Every clip has a poster, `preload="metadata"`, visible controls; one claim per section ("omni-bodied") | Posters on every clip, preload none, Play/Pause on hover/focus |
| https://www.physicalintelligence.company/ | Home is a dated research log: title, date, one-line result | Proof of Work index as dated cards with a one-line result |
| https://linear.app/ | Numbered product chapters (Intake, Plan, Build…), changelog on the home page, restrained palette | Numbered section kickers 01–04; latest Proof of Work on home |
| https://runwayml.com/ | Sticky chapters, video streamed (Mux), reduced-motion respected, nav split by audience | Sticky chapter stage for Proof of Work #1 |
| https://genesis.ai/ | Almost nothing: logo as a lazy muted loop, one CTA | Restraint: tonal grey/blue, no gradients or effects for their own sake |
| https://www.1x.tech/ | Video fades in over the poster (opacity transition) so there is no black flash | Film frames sit on a dark background with the poster underneath |
| https://www.anduril.com/ | Smooth-scroll (Lenis) and full-bleed film | Hero film widens from inset to full bleed as you scroll (no library) |
| https://bostondynamics.com/ | Plain-language headlines ("Changing your idea of what robots can do.") | Short, direct headlines |
| https://www.lumalabs.ai/ | `preload="none"` muted loops until in view | Same lazy pattern |

Patterns not copied: scroll-jacking, smooth-scroll libraries, WebGL heroes, cookie walls. They cost weight on phones and we don't need them.
