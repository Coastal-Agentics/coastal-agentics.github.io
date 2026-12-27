#!/usr/bin/env python3
"""Builds the site pages. Run: python3 _src/build.py (from the site root).

Internal links and assets are relative to each page (the `p` prefix), so the
same files work at the domain root and from a subpath. GitHub stays absolute.
Proof of Work entries stay under writing/ and are linked relatively.

Media that already lived in this repo is referenced in place (reel, TBD film,
sim clips, Proof of Work still) instead of copied a second time.
"""
import os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LIVE = "https://coastal-agentics.github.io"
GH = "https://github.com/Coastal-Agentics"
PLAY = '<svg viewBox="0 0 16 16" aria-hidden="true"><path d="M4 2.5v11l9-5.5z" fill="currentColor"/></svg>'

def pow_entry(p):
    return f"{p}writing/proof-of-work/1-the-walks-held.html"

def pow_entry2(p):
    return f"{p}writing/proof-of-work/2-the-route-replanned.html"

def pow_entry3(p):
    return f"{p}writing/proof-of-work/3-introducing-ca-mark01.html"

def pow_entry4(p):
    return f"{p}writing/proof-of-work/4-the-scripted-pour-held.html"

def pow_rss(p):
    return f"{p}writing/proof-of-work/feed.xml"

def film(p, base, poster, badge, title, aria, webm=True, phone=None, eager=False, cls=""):
    srcs = (f'<source data-src="{p}{base}.webm" type="video/webm">' if webm else "") + f'<source data-src="{p}{base}.mp4" type="video/mp4">'
    ph = f' data-src-phone="{p}{phone}"' if phone else ""
    eg = " data-eager" if eager else ""
    return (f'<div class="film {cls}"><video data-auto data-title="{title}"{ph}{eg} muted loop playsinline preload="none" poster="{p}{poster}" aria-label="{aria}">{srcs}</video>'
            f'<span class="badge">{badge}</span><button class="vbtn" type="button" aria-label="Play {title}">{PLAY}<span>Play</span></button></div>')

def head(p, title, desc, path):
    # Canonical and social URLs are absolute on purpose (crawlers). They are
    # not navigation. Page links below stay relative so a subpath host works.
    # noindex is not set here: the live site should be indexed after merge.
    # The preview deploy adds the robots meta and robots.txt on its own copy.
    canon = LIVE + ("" if path == "/" else path)
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{canon}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Coastal Agentics">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{canon}">
<meta property="og:image" content="{LIVE}/og-image.png">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{title}">
<meta name="twitter:description" content="{desc}">
<meta name="twitter:image" content="{LIVE}/og-image.png">
<meta name="theme-color" content="#F5F7F9">
<link rel="icon" href="{p}assets/favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="{p}assets/site.css">
<script src="{p}assets/site.js" defer></script>
</head>
<body>
<a class="skip" href="#main">Skip to content</a>'''

NAV = [("work/", "Work"), ("proof-of-work/", "Proof of Work"), ("videos/", "Videos"), ("about/", "About")]

def header(p, cur):
    links = "".join(f'<a href="{p}{h}"{" aria-current=page" if h==cur else ""}>{t}</a>' for h, t in NAV)
    big = "".join(f'<a href="{p}{h}">{t}</a>' for h, t in NAV) + f'<a href="{p}#contact">Contact</a>'
    return f'''<header class="hdr"><div class="wrap hdr-in">
<a class="brand" href="{p}" aria-label="Coastal Agentics home"><img src="{p}assets/logo.svg" alt="" width="34" height="34">Coastal Agentics</a>
<nav class="nav" aria-label="Primary">{links}<a class="nav-cta" href="{p}#contact">Contact</a></nav>
<button class="menu-btn" type="button" aria-expanded="false" aria-controls="sheet">Menu</button>
</div></header>
<div class="sheet" id="sheet" role="dialog" aria-modal="true" aria-label="Menu">
<div class="sheet-top"><a class="brand" href="{p}"><img src="{p}assets/logo.svg" alt="" width="34" height="34">Coastal Agentics</a><button class="menu-btn" type="button" style="display:inline-flex">Close</button></div>
<nav aria-label="Menu">{big}</nav>
<p class="sheet-foot">Savannah, Georgia</p>
</div>'''

def footer(p):
    return f'''<footer class="ftr"><div class="wrap">
<div class="ftr-grid">
<div><a class="brand" href="{p}"><img src="{p}assets/logo.svg" alt="" width="34" height="34">Coastal Agentics</a><p style="margin-top:.8rem;max-width:22rem">Good behavior, by design. Behavioral design for agents, from Savannah, Georgia.</p></div>
<div><h4>Explore</h4><ul><li><a href="{p}work/">Work</a></li><li><a href="{p}proof-of-work/">Proof of Work</a></li><li><a href="{p}videos/">Videos</a></li><li><a href="{p}about/">About</a></li></ul></div>
<div><h4>Follow</h4><ul><li><a href="{pow_rss(p)}">Proof of Work RSS</a></li><li><a href="{GH}">GitHub</a></li><li><a href="{p}#contact">Contact</a></li></ul></div>
</div>
<div class="ftr-bottom"><span>Savannah, Georgia · Founded October 1, 2026</span><span>Every clip is labeled: trained, pretrained, scripted or concept.</span></div>
</div></footer>
<dialog class="reel" aria-label="Demo reel with sound"><button class="close" type="button">Close</button>
<video controls playsinline preload="none" data-src="{p}media/reel/reel-v7-720p.mp4" poster="{p}media/reel/reel-v7-poster.jpg" aria-label="Demo reel, 81 seconds, with music. Simulation and concept animation, each shot labeled on screen."></video>
<p>Demo reel · 81 s · every shot labeled on screen (simulation: trained, pretrained or scripted; or concept animation). Music: Cloud Mechanics by QubeSounds (Pixabay).</p></dialog>
</body></html>'''

def closer(p):
    # work-with-us keeps the contact link used by the existing writing pages.
    # email_off / email_on keep the address a real mailto on the review tunnel.
    return f'''<section id="contact" class="closer"><div class="wrap" id="work-with-us">
<p class="kicker rv"><span class="n">—</span> Work with us</p>
<div class="row" style="margin-top:1.2rem">
<h2 class="rv"><span class="line">Better behavior.</span><span class="line">Shared possibility.</span></h2>
<div class="rv d1" style="display:grid;gap:1.2rem">
<p>We work alongside organizations, communities and industry on how intelligent systems fit the places they serve, through research partnerships and field work.</p>
<div class="ctas"><!--email_off--><a class="btn" href="mailto:hello@coastalagentics.com">hello@coastalagentics.com</a><!--email_on--><a class="btn btn-ghost" href="{GH}">GitHub</a></div>
</div></div></div></section>'''

# ---------- Clip data (credits copied from the live Videos page) ----------
CLIPS = [
 ("walk", "media/sim/g1-walk", "media/sim/g1-walk-loop.jpg", "Simulation · pretrained", "Walk",
  "Simulation · MuJoCo · pretrained walking policy (MuJoCo Playground).",
  "Credit: Unitree G1 model. Full-body walking policy from Google DeepMind MuJoCo Playground. Coastal Agentics did not train this policy.", True),
 ("recovery", "media/sim/h1-2-push", "media/sim/h1-2-push-loop.jpg", "Simulation · pretrained", "Recovery",
  "Simulation · MuJoCo · pretrained walking policy (Unitree rl_gym).",
  "Credit: Unitree H1-2 model and pretrained leg walking policy from unitree_rl_gym. Coastal Agentics did not train this policy. The upper body is held; the shove is at three seconds.", True),
 ("stacking", "media/sim/robotiq-stack", "media/sim/robotiq-stack-loop.jpg", "Simulation · scripted", "Stacking",
  "Simulation · MuJoCo · scripted grasp. Not a learned policy.",
  "Credit: Robotiq 2F-85 model from Google DeepMind MuJoCo Menagerie. Hand-written pick-and-stack script.", True),
 ("in-hand", "media/sim/leap-reorient", "media/sim/leap-reorient-loop.jpg", "Simulation · pretrained", "In hand",
  "Simulation · MuJoCo · pretrained in-hand policy (MuJoCo Playground).",
  "Credit: LEAP Hand model. In-hand reorient policy from Google DeepMind MuJoCo Playground. Coastal Agentics did not train this policy.", True),
 ("waypoint", "media/work/waypoint", "media/work/waypoint.jpg", "Simulation · trained", "Waypoints",
  "Simulation · Unitree Go2 · trained waypoint navigation in a warehouse scene.",
  "From the demo reel. Labeled Trained on screen.", False),
 ("spot", "media/work/spot", "media/work/spot.jpg", "Simulation · pretrained", "Spot walk",
  "Simulation · MuJoCo · Spot · open-source walking policy.",
  "From the demo reel. Coastal Agentics did not train this policy.", False),
 ("tbd", "media/tbd-stair-hop", "media/tbd-stair-hop-poster.jpg", "Concept animation", "TBD",
  "Concept animation · working name TBD. Keyframed in Blender; not a physics simulation.",
  "A small robot rolls to a staircase, unfolds, flies to the top, lands and folds back up.", False),
]

def cases(p):
    return f'''<div class="cases">
<article class="case">
 <div class="case-media rv">{film(p,"media/tbd-stair-hop","media/tbd-stair-hop-poster.jpg","Concept animation","TBD concept animation","Concept animation. A small robot, working name TBD, rolls to a staircase, unfolds, flies to the top, lands and folds back up. Not a physics simulation.",webm=False)}</div>
 <div class="case-copy rv d1"><p class="meta"><span>01</span><span>Concept animation</span><span>Working name TBD</span></p>
  <h3>Our first robotic system.</h3>
  <p>We've begun development on our first robotic system: a small robot that rolls on the ground and flies over obstacles like stairs.</p>
  <div class="ctas"><a class="btn" href="{p}work/tbd.html">See the project</a><a class="btn btn-ghost" href="{p}work/tbd-sim/">Try the simulator</a></div></div>
</article>
<article class="case">
 <div class="case-media rv">{film(p,"media/work/waypoint","media/work/waypoint.jpg","Simulation · trained","trained waypoint clip","Simulation. A quadruped follows waypoints through a warehouse scene. Labeled Trained on screen.",webm=False)}</div>
 <div class="case-copy rv d1"><p class="meta"><span>02</span><span>Simulation · trained</span></p>
  <h3>A space to test.</h3>
  <p>Making behavior visible, beginning with simulated environments. Here, waypoint navigation trained in a warehouse scene.</p>
  <div class="ctas"><a class="btn btn-ghost" href="{p}videos/">All clips</a></div></div>
</article>
</div>'''

PILLARS = [("01","Research","How decentralized agents learn in simulation, and how that behavior carries over to software and edge devices."),
           ("02","Field work","Experiments taken out of the lab and into real places, built alongside the people who know those places best."),
           ("03","Open tools","Everything we use is open, so the work can be checked, repeated and carried on by anyone.")]
BELIEFS = [("01","People","Those who work alongside an agent should have a say in how it behaves."),
           ("02","Place","Systems belong close to where they run, shaped by people who know that place."),
           ("03","Openness","Our tools and methods are open. Reward functions are published, because they determine what an agent does."),
           ("04","Trust","Every dataset records who made it. Anyone who works with us can leave with everything."),
           ("05","Safety","Monitoring and constraints are in place before an agent runs."),
           ("06","Decentralization","We favor many small agents on edge devices, close to the people they serve, over one distant system.")]

def pillars():
    return '<div class="pillars">' + "".join(f'<article class="card rv d{i}"><p class="num">{n}</p><h3>{t}</h3><p>{d}</p></article>' for i,(n,t,d) in enumerate(PILLARS)) + '</div>'
def beliefs():
    return '<ul class="beliefs">' + "".join(f'<li class="rv d{i%3}"><h3><span>{n}</span>{t}</h3><p>{d}</p></li>' for i,(n,t,d) in enumerate(BELIEFS)) + '</ul>'

def principles_section():
    return f'''<section class="sec"><div class="wrap">
<p class="kicker rv"><span class="n">04</span> What we believe</p>
<div class="sec-head"><h2 class="rv"><span class="line">The future should have</span><span class="line">a local point of view.</span></h2><p class="rv d1">Built with people. Grounded in place. Open enough to earn trust.</p></div>
{beliefs()}</div></section>'''

# ---------- Home ----------
def home():
    p = ""
    steps = [
     ("walk","Walking","Simulation · pretrained","0 falls","in 20 trials","Five tests on each of four setups: stand, walk, turn, side-step, and a sideways shove during a walk. None of the robots fell.","Unitree G1 · full-body walking policy from MuJoCo Playground. Not trained by us."),
     ("recovery","Recovery","Simulation · pretrained","0.490 m/s","at a 0.5 m/s command","Unitree's H1-2 policy tracked the command closely and stayed up after a shove at three seconds.","Unitree H1-2 · pretrained leg policy from unitree_rl_gym. Not trained by us."),
     ("stacking","Stacking","Simulation · scripted","7 of 10","full towers","A scripted two-finger gripper lifted a cube, a cylinder and a sphere without slipping, and stacked a full three-block tower in 7 of 10 tries.","Robotiq 2F-85 · hand-written pick-and-stack script. Not a learned policy."),
     ("in-hand","In hand","Simulation · pretrained","15 of 15","kept in the palm","A pretrained LEAP Hand policy never dropped the cube. It reached the target angle in 4 of 15 tries.","LEAP Hand · in-hand policy from MuJoCo Playground. Not trained by us."),
     ("table","What did not hold","Simulation · scripted","0 of 8","table stacks · 0 of 5 pours","A G1 at a table with a scripted arm reach dropped every block and never held the cup. Next: collision-aware arm planning, then a training plan.","G1 with Dex3 hand · scripted inverse-kinematics reach. Not a learned policy."),
    ]
    cmap = {c[0]: c for c in CLIPS}
    stage = ""; stepshtml = ""
    for i,(k,h,tag,stat,unit,body,credit) in enumerate(steps):
        if k in cmap:
            c = cmap[k]; lb = c[1]+"-loop" if "/sim/" in c[1] else c[1]; lp = lb+".jpg" if "/sim/" in c[1] else c[2]
            f = film(p,lb,lp,c[3],c[4]+" clip",c[5],webm=c[7])
        else:
            f = '<div class="film" style="display:grid;place-items:center;background:#0E1621"><p style="text-align:center;color:#8FB2D8;font-size:clamp(1.6rem,3vw,2.6rem);font-weight:600;letter-spacing:-.03em;line-height:1.15">0 of 8 stacks<br>0 of 5 pours<br><span style="font-size:.9rem;font-weight:500;color:#7F91A6;letter-spacing:0">No clip: we did not brand the failed runs.</span></p></div>'
        stage += f.replace('class="film ', f'class="film {"on" if i==0 else ""} ',1)
        inline = f if k not in cmap else film(p,lb,lp,cmap[k][3],cmap[k][4]+" clip (inline)",cmap[k][5],webm=cmap[k][7])
        stepshtml += f'''<article class="ch-step"><p class="kicker"><span class="n">0{i+1}</span> {h}</p><span class="tag">{tag}</span>
<p class="stat">{stat}<small>{unit}</small></p><p>{body}</p><p class="credit">{credit}</p><div class="inline-film">{inline}</div></article>'''
    bars = "".join("<i></i>" for _ in steps)
    marq = "".join(f'<span><b>{a}</b> · {b}</span>' for a,b in [("Trained","waypoint navigation"),("Pretrained","walking and recovery"),("Scripted","grasping and stacking"),("Pretrained","in-hand control"),("Concept","TBD animation"),("Labeled","on every shot")])
    body = f'''{head(p,"Coastal Agentics · Good behavior, by design","Coastal Agentics designs and tests how AI agents act before they meet the world. From Savannah, Georgia.","/")}
{header(p,"")}
<main id="main">
<section class="hero"><div class="wrap">
 <p class="hero-kicker"><span>Behavioral design for agents</span><span>Savannah, Georgia</span></p>
 <div class="hero-grid">
  <h1><span class="line"><span>Good behavior,</span></span><span class="line"><span>by design.</span></span></h1>
  <div class="hero-aside rv d2"><p class="lede">We design and test how AI agents act before they meet the world.</p>
   <p class="mission">Make coastal Georgia the place where agent behavior gets designed, tested and trusted.</p>
   <div class="ctas"><a class="btn" href="videos/#reel" data-reel>{PLAY} Watch the reel</a><a class="btn btn-ghost" href="proof-of-work/">Read Proof of Work</a></div></div>
 </div></div>
 <div class="wrap hero-stage"><div class="hero-stick">
  {film(p,"media/reel/reel-v7-hero-720p","media/reel/reel-v7-poster.jpg","Simulation","hero loop","Muted loop from the demo reel: a warehouse route preview, then trained waypoint navigation. Simulation, labeled on screen.",phone="media/reel/reel-v7-hero-720p.mp4",eager=True,cls="hero-film")}
  <div class="hero-meta"><span>From the demo reel · simulation, labeled on every shot</span><a class="tlink" href="videos/#reel" data-reel>Watch with sound <span>→</span></a></div>
 </div></div>
</section>
<div class="marquee" aria-hidden="true"><div class="marquee-track">{marq}{marq}</div></div>
<section class="statement"><div class="wrap">
 <p class="kicker rv"><span class="n">01</span> What we do</p>
 <p class="big" style="margin-top:1.5rem">Intelligence is one thing. How it acts is another. Our subject is the behavior of intelligent agents: how they learn, what they optimize for, and how they act out in the world.</p>
 <div class="sub"><p class="rv">The intelligence that runs within public systems will be shaped somewhere, by someone. We want a meaningful share of it shaped here, by people who live here, with tools anyone can inspect.</p><div class="rv d1">{""}</div></div>
 <div style="margin-top:3rem">{pillars()}</div>
</div></section>
<section class="on-night"><div class="wrap">
 <div style="padding-top:clamp(4.5rem,9vw,8rem)">
  <p class="kicker rv"><span class="n">02</span> Proof of Work · #1 · 26 November 2026</p>
  <div class="sec-head"><h2 class="rv"><span class="line">The walks held.</span><span class="line">The table work did not.</span></h2><p class="rv d1">A numbered series on what we ran, what worked, what failed and what's next. This week: walking and hand tests in MuJoCo. Every clip is a simulation.</p></div>
 </div>
 <div class="chapters"><div class="ch-steps">{stepshtml}</div>
  <div class="ch-stage"><div class="ch-stack">{stage}</div><div class="ch-progress" aria-hidden="true">{bars}</div></div></div>
 <div class="pow-cta"><a class="btn" href="{pow_entry(p)}">Read #1</a><a class="btn" href="{pow_entry2(p)}">Read #2</a><a class="btn" href="{pow_entry3(p)}">Read #3</a><a class="btn" href="{pow_entry4(p)}">Read #4</a><a class="btn btn-ghost" href="proof-of-work/">All entries</a><a class="btn btn-ghost" href="{pow_rss(p)}">Follow by RSS</a></div>
</div></section>
<section class="sec" id="work"><div class="wrap">
 <p class="kicker rv"><span class="n">03</span> Selected work</p>
 <div class="sec-head"><h2 class="rv"><span class="line">A space to test.</span><span class="line">A way to understand.</span></h2><p class="rv d1">Making behavior visible, beginning with simulated environments and a concept robot.</p></div>
 {cases(p)}
 <p style="margin-top:3rem" class="rv"><a class="tlink" href="work/">All work <span>→</span></a></p>
</div></section>
{principles_section()}
{closer(p)}
</main>
{footer(p)}'''
    return body

def work_index():
    p = "../"
    return f'''{head(p,"Work · Coastal Agentics","Selected work from Coastal Agentics.","/work/")}
{header(p,"work/")}
<main id="main"><section class="page-hero"><div class="wrap">
<p class="kicker">Selected work</p><h1><span class="line">A space to test.</span><span class="line">A way to understand.</span></h1>
<p class="lede">Making behavior visible, beginning with simulated environments. Every clip is labeled: trained, pretrained, scripted or concept.</p></div></section>
<section class="sec" style="padding-top:1rem"><div class="wrap">{cases(p)}</div></section>
{closer(p)}</main>{footer(p)}'''

def tbd():
    p = "../"
    return f'''{head(p,"TBD · Coastal Agentics","A small robot that rolls on the ground and flies over obstacles like stairs. Working name TBD.","/work/tbd.html")}
{header(p,"work/")}
<main id="main"><section class="page-hero"><div class="wrap">
<p class="kicker"><a href="./" style="text-decoration:none">Work</a> <span class="n">/</span> Working name TBD</p>
<h1><span class="line">Rolls on the ground.</span><span class="line">Flies over the stairs.</span></h1>
<p class="lede">We've begun development on our first robotic system: a small robot that rolls on the ground and flies over obstacles like stairs.</p></div></section>
<div class="wrap">{film(p,"media/tbd-stair-hop","media/tbd-stair-hop-poster.jpg","Concept animation","TBD concept animation","Concept animation. A small robot, working name TBD, rolls to a staircase, unfolds, flies to the top, lands and folds back up. Not a physics simulation.",webm=False,eager=True)}
<p class="caption"><span>Concept animation · keyframed in Blender · not a physics simulation</span><span>Working name TBD</span></p></div>
<section class="sec"><div class="wrap">
<div class="results rv"><div><b>01</b><span>Status</span><em>Concept and early design</em></div><div><b>2</b><span>Ways to move</span><em>Roll, then fly</em></div><div><b>1</b><span>Browser physics sim</span><em>Estimated parameters</em></div><div><b>TBD</b><span>Name</span><em>Working name</em></div></div>
</div></section>
<section class="sec" style="padding-top:0"><div class="wrap">
<div class="rv" style="max-width:36rem;display:grid;gap:.9rem">
<p class="kicker"><span class="n">Simulation</span> Estimated parameters</p>
<h2>Try the simulator.</h2>
<p>A browser physics simulation of TBD, working name. Estimated parameters, not measured. It is not the concept animation above.</p>
<div class="ctas"><a class="btn" href="tbd-sim/">Try the simulator</a></div>
</div></div></section>
<section class="sec" style="padding-top:0"><div class="wrap">
<p class="kicker rv">Next</p><div class="sec-head"><h2 class="rv">From concept to a real demo.</h2><p class="rv d1">Placeholder for Nye: link the real-life demo one-pager here once it's approved.</p></div>
</div></section>
{closer(p)}</main>{footer(p)}'''

def pow_index():
    p = "../"
    return f'''{head(p,"Proof of Work · Coastal Agentics","A numbered series: what we ran, what worked, what failed and what's next.","/proof-of-work/")}
{header(p,"proof-of-work/")}
<main id="main"><section class="page-hero"><div class="wrap">
<p class="kicker">Series</p><h1>Proof of Work</h1>
<p class="lede">A numbered series. What we ran, what worked, what failed and what's next. Every clip is labeled: trained, pretrained, scripted or concept.</p>
<div class="follow"><span><b>Follow the series.</b> <span class="muted">New entries go to the feed first.</span></span><div class="ctas"><a class="btn" href="{pow_rss(p)}">RSS feed</a><span class="todo">Email updates · Nye to decide</span></div></div>
</div></section>
<section style="padding-bottom:4rem"><div class="wrap" style="display:grid;gap:1.25rem">
<a class="entry-card rv" href="{pow_entry4(p)}"><div class="shot"><img src="{p}media/pow/4-g1-bartender.jpg" alt="" loading="lazy"><span class="badge">Simulation</span></div>
<div class="case-copy"><p class="meta"><span>#4</span><span>25 December 2026</span><span>Simulation</span></p><h3 style="font-size:clamp(1.6rem,3vw,2.4rem)">The scripted pour held. The contact grasp did not.</h3><p>A scripted G1 poured into the serving glass and filled it to 0.72 with no spill. The hold was a grasp-assist weld. Contact-only grasps did not lift the bottle.</p><span class="tlink">Read #4 <span>→</span></span></div></a>
<a class="entry-card rv" href="{pow_entry3(p)}"><div class="shot"><img src="{p}media/pow/3-introducing-ca-mark01.jpg" alt="" loading="lazy"><span class="badge">Concept</span></div>
<div class="case-copy"><p class="meta"><span>#3</span><span>19 December 2026</span><span>Simulation</span></p><h3 style="font-size:clamp(1.6rem,3vw,2.4rem)">Introducing CA Mark01.</h3><p>Our first versioned hybrid robot asset: a small rolling robot that folds and unfolds to hop obstacles like stairs. The browser simulator is live. No physical CA Mark01 has been built yet.</p><span class="tlink">Read #3 <span>→</span></span></div></a>
<a class="entry-card rv" href="{pow_entry2(p)}"><div class="shot"><img src="{p}media/pow/g1-reroute.jpg" alt="" loading="lazy"><span class="badge">Simulation</span></div>
<div class="case-copy"><p class="meta"><span>#2</span><span>13 December 2026</span><span>Simulation</span></p><h3 style="font-size:clamp(1.6rem,3vw,2.4rem)">Humanoids that replan, carry and take a shove.</h3><p>The G1 replans around an obstacle that appears mid-walk. Fine-tuning for pushes cut falls from 137 to 46 of 256 test episodes.</p><span class="tlink">Read #2 <span>→</span></span></div></a>
<a class="entry-card rv" href="{pow_entry(p)}"><div class="shot"><img src="{p}media/pow/1-the-walks-held.jpg" alt="" loading="lazy"><span class="badge">Simulation</span></div>
<div class="case-copy"><p class="meta"><span>#1</span><span>26 November 2026</span><span>MuJoCo</span></p><h3 style="font-size:clamp(1.6rem,3vw,2.4rem)">The walks held. The table work did not.</h3><p>Pretrained walking policies stayed up and recovered from a shove. A scripted gripper stacked 7 of 10 towers. A scripted G1 at a table stacked none of 8.</p><span class="tlink">Read #1 <span>→</span></span></div></a>
<div class="results rv" style="margin:1.5rem 0"><div><b data-count="20">20</b><span>walking trials</span><em>0 falls · pretrained</em></div><div><b>7/10</b><span>full towers</span><em>scripted gripper</em></div><div><b>15/15</b><span>cube kept in palm</span><em>pretrained hand</em></div><div><b>0/8</b><span>table stacks</span><em>scripted arm</em></div></div>
<a class="entry-card rv" href="humanoid-showcase-plan/"><div class="shot"><img src="humanoid-showcase-plan/architecture.png" alt="" loading="lazy" style="object-fit:contain;background:#fff"><span class="badge">Plan</span></div>
<div class="case-copy"><p class="meta"><span>Plan</span><span>Pierce Rudman</span><span>Not started</span></p><h3 style="font-size:clamp(1.6rem,3vw,2.4rem)">Humanoid decision showcase</h3><p>A plan for a simulated Unitree G1 humanoid that walks, picks up and places blocks, and makes a checkable decision when an obstacle appears. The work has not started.</p><span class="tlink">Read the plan <span>→</span></span></div></a>
</div></section>
{closer(p)}</main>{footer(p)}'''

def videos():
    p = "../"
    chips = '<a href="#reel">Reel</a>' + "".join(f'<a href="#{c[0]}">{c[4]}</a>' for c in CLIPS)
    grid = "".join(f'<article class="clip rv" id="{c[0]}">{film(p,c[1],c[2],c[3],c[4]+" clip",c[5],webm=c[7])}<h3>{c[4]}</h3><p>{c[5]}</p><p class="credit">{c[6]}</p></article>' for c in CLIPS)
    return f'''{head(p,"Videos · Coastal Agentics","Simulation clips and concept animation, labeled on every shot.","/videos/")}
{header(p,"videos/")}
<main id="main"><section class="page-hero"><div class="wrap">
<p class="kicker">Videos</p><h1>Simulation clips.</h1>
<p class="lede">Every clip is a simulation or a concept animation, labeled on screen. Credits name the model and whether the motion is trained, pretrained or scripted.</p>
<nav class="chips" aria-label="Jump to a clip">{chips}</nav></div></section>
<section id="reel" class="wrap" style="padding-bottom:3rem">
<div class="film" style="aspect-ratio:16/9"><video controls playsinline preload="none" poster="{p}media/reel/reel-v7-poster.jpg" aria-label="Demo reel, 81 seconds, with music. Every shot labeled."><source src="{p}media/reel/reel-v7-720p.mp4" type="video/mp4"></video></div>
<div class="clip"><h3>Demo reel</h3><p>81 seconds, with sound. Trained waypoint navigation in a warehouse, pretrained walking and recovery, scripted grasping and stacking, an in-hand policy, and the TBD concept robot. Music: Cloud Mechanics by QubeSounds (Pixabay).</p></div>
</section>
<section class="wrap grid2" style="padding-bottom:4rem">{grid}</section>
<div class="wrap"><p class="note">These clips are not evidence of work in the field. A table-work clip and a successful Unitree-hand grasp are not in this set yet.</p></div>
<div style="height:3rem"></div>
</main>{footer(p)}'''

def about():
    p = "../"
    return f'''{head(p,"About · Coastal Agentics","Behavioral design for agents, from Savannah, Georgia.","/about/")}
{header(p,"about/")}
<main id="main"><section class="page-hero"><div class="wrap">
<p class="kicker">About</p><h1><span class="line">Intelligence is one thing.</span><span class="line">How it acts is another.</span></h1>
<p class="lede">Make coastal Georgia the place where agent behavior gets designed, tested and trusted.</p></div></section>
<section class="sec" style="padding-top:1rem"><div class="wrap">
<div class="grid2 rv"><p class="lede">Our subject is the behavior of intelligent agents: how they learn, what they optimize for, and how they act once they are out in the world.</p><p class="lede">The intelligence that runs within public systems will be shaped somewhere, by someone. We want a meaningful share of it shaped here, by people who live here, with tools anyone can inspect.</p></div>
<div style="margin-top:3rem">{pillars()}</div></div></section>
{principles_section()}
<section class="sec" style="padding-top:0"><div class="wrap"><div class="results rv"><div><b>2026</b><span>Founded</span><em>October 1</em></div><div><b>GA</b><span>Savannah, Georgia</span><em>Home base</em></div><div><b>Open</b><span>Tools and methods</span><em>On GitHub</em></div><div><b>Team</b><span>People section</span><em>Nye to decide</em></div></div></div></section>
{closer(p)}</main>{footer(p)}'''

PAGES = {"index.html": home, "work/index.html": work_index, "work/tbd.html": tbd,
         "proof-of-work/index.html": pow_index, "videos/index.html": videos, "about/index.html": about}
for path, fn in PAGES.items():
    full = os.path.join(ROOT, path); os.makedirs(os.path.dirname(full), exist_ok=True)
    open(full, "w").write(fn()); print("wrote", path)
