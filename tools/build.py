#!/usr/bin/env python3
"""Builds the four pages of The Kindred Project test site from one shared header and footer.
Run from anywhere:  python3 tools/build.py   (writes the .html files into the site root)."""
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent
EMAIL = "thekindredproject.outreach@gmail.com"
GOFUNDME = "https://www.gofundme.com/f/empowering-immigrant-youth-through-education"

# The original site's title images, used as the menu.
NAV = [
    ("voicesofkindred.html", "assets/img/btn-voices.svg", "Voices of Kindred", 395),
    ("ourmission.html", "assets/img/btn-mission.svg", "Our Mission", 349),
    ("getincontact.html", "assets/img/btn-contact.svg", "Get In Contact", 396),
]


def head(title, description):
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1" />
  <title>{title}</title>
  <meta name="description" content="{description}" />
  <meta name="theme-color" content="#ffffff" />
  <meta property="og:title" content="{title}" />
  <meta property="og:description" content="{description}" />
  <link rel="icon" href="favicon.svg" type="image/svg+xml" />
  <link rel="preconnect" href="https://fonts.googleapis.com" />
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
  <link href="https://fonts.googleapis.com/css2?family=Caveat:wght@500;700&family=Instrument+Sans:wght@400;500;600&family=Instrument+Serif:ital@0;1&family=IBM+Plex+Mono:wght@400;500&display=swap" rel="stylesheet" />
  <link rel="stylesheet" href="assets/css/site.css" />
</head>
<body>
  <a class="skip-link" href="#main">Skip to content</a>
"""


def masthead(current):
    links = "\n".join(
        f'        <a href="{href}"{" aria-current=\"page\"" if href == current else ""}>'
        f'<img src="{src}" alt="{label}" width="{w}" height="150" /></a>'
        for href, src, label, w in NAV
    )
    return f"""
  <header class="masthead" data-masthead>
    <div class="masthead-bar" data-bar>
      <a class="brand" href="index.html" aria-label="The Kindred Project, home">
        <span class="brand-the">The</span>
        <span class="brand-box">Kindred</span>
        <span class="brand-project">Project</span>
      </a>
      <button type="button" class="menu-toggle" data-menu-toggle aria-expanded="false" aria-controls="site-nav" aria-label="Open menu">
        <svg viewBox="0 0 20 20" aria-hidden="true">
          <path class="bars" d="M3 6.5 H17 M3 13.5 H17"></path>
          <path class="cross" d="M4.5 4.5 L15.5 15.5 M15.5 4.5 L4.5 15.5"></path>
        </svg>
      </button>
      <nav id="site-nav" class="nav" data-nav aria-label="Main">
{links}
      </nav>
    </div>
  </header>
"""


FOOTER = f"""
  <footer class="site-footer">
    <div class="wrap footer-grid">
      <div class="footer-logos">
        <figure>
          <img src="assets/img/logo-kindred-project.svg" alt="The Kindred Project logo" width="400" height="400" loading="lazy" />
          <figcaption>College+</figcaption>
        </figure>
        <figure>
          <img src="assets/img/logo-kindred-kids.svg" alt="The Kindred Kids logo" width="640" height="640" loading="lazy" />
          <figcaption>High school</figcaption>
        </figure>
      </div>
      <div class="footer-text">
        <p class="footer-tagline">Making education truly for all.</p>
        <p>Washington, DC &middot; connecting students globally</p>
        <p><a href="mailto:{EMAIL}">{EMAIL}</a></p>
      </div>
      <nav class="footer-nav" aria-label="Footer">
        <a href="index.html">Home</a>
        <a href="voicesofkindred.html">Voices of Kindred</a>
        <a href="ourmission.html">Our Mission</a>
        <a href="getincontact.html">Get In Contact</a>
      </nav>
    </div>
    <p class="wrap footer-copy">&copy; <span data-year>2026</span> The Kindred Project</p>
  </footer>

  <script src="assets/js/site.js" defer></script>
</body>
</html>
"""

# Hand-drawn style line art, reused on the contact page.
CAPITOL = """<svg class="capitol" viewBox="0 0 220 90" aria-hidden="true">
  <path d="M4 84 H216" />
  <path d="M22 84 V64 H88 M132 64 H198 V84" />
  <path d="M28 64 V84 M36 64 V84 M44 64 V84 M52 64 V84 M60 64 V84 M68 64 V84 M76 64 V84 M144 64 V84 M152 64 V84 M160 64 V84 M168 64 V84 M176 64 V84 M184 64 V84 M192 64 V84" />
  <path d="M88 84 V60 H132 V84 M86 60 L110 51 L134 60" />
  <path d="M92 51 H128 V43 H92 Z" />
  <path d="M95 43 V51 M99 43 V51 M103 43 V51 M107 43 V51 M111 43 V51 M115 43 V51 M119 43 V51 M123 43 V51" />
  <path d="M94 43 C94 22, 126 22, 126 43" />
  <path d="M102 41 C102 29, 104 26, 110 25 C116 26, 118 29, 118 41" />
  <path d="M106 25 V18 H114 V25 M106 18 C106 13, 114 13, 114 18 M110 13 V7" />
</svg>"""

MONUMENT = """<svg class="monument" viewBox="0 0 24 120" aria-hidden="true">
  <path d="M5 118 L9 14 L12 4 L15 14 L19 118 Z M9 14 H15" />
</svg>"""


def page(name, title, description, body):
    html = head(title, description) + masthead(name) + body + FOOTER
    (OUT / name).write_text(html, encoding="utf-8")


# ─── Home ──────────────────────────────────────────────────────────────────────
HOME = f"""
  <main id="main">
    <section class="hero wrap">
      <div class="hero-copy">
        <p class="scrawl hero-hello">welcome &mdash;</p>
        <h1 class="hero-title">Giving <span class="boxed">youth worldwide</span> the tools they need to <em>succeed.</em></h1>
        <dl class="ledger">
          <div><dt>Countries reached</dt><dd>4+</dd></div>
          <div><dt>Active programs</dt><dd>2</dd></div>
          <div><dt>Founded</dt><dd>2025</dd></div>
        </dl>
      </div>
      <div class="hero-photos" aria-hidden="true">
        <img class="snap snap-a" src="assets/img/snap-classroom.svg" alt="" width="570" height="760" />
        <img class="snap snap-b" src="assets/img/snap-lockers.svg" alt="" width="760" height="570" />
      </div>
    </section>

    <section class="programs wrap" aria-labelledby="programs-title">
      <div class="section-head">
        <p class="kicker">Our programs</p>
        <h2 id="programs-title">Two programs, two age groups.</h2>
      </div>
      <div class="program-cards">
        <figure class="program">
          <img src="assets/img/logo-kindred-project.svg" alt="The Kindred Project logo" width="400" height="400" loading="lazy" />
          <figcaption><strong>The Kindred Project</strong><span class="tag">College+</span></figcaption>
        </figure>
        <figure class="program program-kids">
          <img src="assets/img/logo-kindred-kids.svg" alt="The Kindred Kids logo" width="640" height="640" loading="lazy" />
          <figcaption><strong>The Kindred Kids</strong><span class="tag">High school</span></figcaption>
        </figure>
      </div>
    </section>

    <section class="purpose">
      <div class="wrap purpose-grid">
        <p class="kicker">Our purpose</p>
        <h2 class="purpose-title">Education is a right, <em>not a privilege.</em></h2>
        <div class="purpose-body">
          <p>The Kindred Project works at the intersection of policy, advocacy, and youth empowerment &mdash; because every young person deserves access to quality education, regardless of where they were born.</p>
          <a class="text-link" href="ourmission.html">Learn about our mission</a>
        </div>
      </div>
    </section>

    <section class="pillars wrap" aria-labelledby="pillars-title">
      <div class="section-head">
        <p class="kicker">What we do</p>
        <h2 id="pillars-title">Three pillars of change</h2>
      </div>
      <ol class="pillar-list">
        <li>
          <a href="voicesofkindred.html">
            <span class="pillar-num">01</span>
            <span class="pillar-text"><strong>Amplify Youth Voices</strong>We give students a global stage to share ideas on education policy, equity, and innovation through our Voices of Kindred contest.</span>
          </a>
        </li>
        <li>
          <a href="ourmission.html">
            <span class="pillar-num">02</span>
            <span class="pillar-text"><strong>Advance Education Policy</strong>We advocate for systemic changes that improve access, reduce barriers, and prioritize historically underserved learners.</span>
          </a>
        </li>
        <li>
          <a href="getincontact.html">
            <span class="pillar-num">03</span>
            <span class="pillar-text"><strong>Build Global Community</strong>We connect students, educators, and changemakers across borders &mdash; because diverse perspectives create the most powerful solutions.</span>
          </a>
        </li>
      </ol>
    </section>

    <section class="happening" id="whats-happening" aria-labelledby="happening-title">
      <div class="wrap">
        <div class="happening-head">
          <h2 id="happening-title">What&rsquo;s happening</h2>
          <p>Stay up to date with contests, webinars, meetups, and more.</p>
        </div>
        <div class="board">
          <a class="pin-note" href="voicesofkindred.html">
            <span class="pin-note-label">Up next</span>
            <strong>Voices of Kindred</strong>
            Our global video submission contest is launching soon.
            <span class="pin-note-more">Find out more</span>
          </a>
          <figure class="polaroid p1"><img src="assets/img/snap-hall-trio.svg" alt="Three students holding The Kindred Project sign in a school hallway" width="760" height="570" loading="lazy" /></figure>
          <figure class="polaroid p2"><img src="assets/img/snap-desks.svg" alt="Two students holding The Kindred Project sign at their desks" width="570" height="760" loading="lazy" /></figure>
          <figure class="polaroid p3"><img src="assets/img/snap-stairs.svg" alt="A student smiling with The Kindred Project sign by a staircase" width="760" height="570" loading="lazy" /></figure>
          <figure class="polaroid p4"><img src="assets/img/snap-classroom-flag.svg" alt="A teacher holding The Kindred Project sign in her classroom" width="570" height="760" loading="lazy" /></figure>
          <figure class="polaroid p5"><img src="assets/img/snap-maps.svg" alt="A teacher holding The Kindred Project sign beside old maps" width="760" height="570" loading="lazy" /></figure>
          <figure class="polaroid p6"><img src="assets/img/snap-doorway.svg" alt="Four students holding The Kindred Project sign by a classroom door" width="570" height="760" loading="lazy" /></figure>
          <p class="scrawl board-note">the sign gets around&hellip;</p>
        </div>
      </div>
    </section>

    <section class="cta">
      <div class="wrap cta-inner">
        <h2>Ready to make a difference?</h2>
        <div>
          <p>Join our community of young advocates and help shape the future of education.</p>
          <div class="btn-row">
            <a class="btn" href="voicesofkindred.html">Submit your voice</a>
            <a class="btn btn-paper" href="getincontact.html">Get in contact</a>
          </div>
        </div>
      </div>
    </section>
  </main>
"""

# ─── Our Mission ───────────────────────────────────────────────────────────────
MISSION = f"""
  <main id="main">
    <section class="page-head wrap">
      <h1 class="wordmark"><img src="assets/img/btn-mission.svg" alt="Our Mission" width="349" height="150" /></h1>
      <div class="page-head-text">
        <p class="scrawl">who are we?</p>
        <p>Learn more about the Kindred Project&rsquo;s mission to make education truly for all.</p>
      </div>
    </section>

    <section class="statement">
      <div class="wrap">
        <blockquote>
          <p>Here at The Kindred Project, we have a mission to make education <span class="boxed">truly for all.</span> By advancing education policy, creating accessibility worldwide, and highlighting youth voices, The Kindred Project is making student dreams turn into a reality &mdash; both now, and for the generations to come.</p>
        </blockquote>
      </div>
    </section>

    <section class="values wrap" aria-labelledby="values-title">
      <div class="section-head">
        <p class="kicker">What we believe</p>
        <h2 id="values-title">Our core values</h2>
      </div>
      <dl class="value-list">
        <div><dt><span>i.</span> Equity</dt><dd>We believe geography, background, and circumstance should never determine the quality of education a young person receives.</dd></div>
        <div><dt><span>ii.</span> Amplification</dt><dd>The people most affected by education systems are students themselves. We center their voices in every conversation about change.</dd></div>
        <div><dt><span>iii.</span> Action</dt><dd>We don&rsquo;t just talk about change &mdash; we advocate for it, partner with institutions, and push for policies that make a real difference.</dd></div>
        <div><dt><span>iv.</span> Community</dt><dd>Change is collective. We bring together students, educators, and advocates from around the world to build something bigger than any one of us.</dd></div>
      </dl>
    </section>

    <section class="programs programs-slim wrap" aria-labelledby="programs-title">
      <div class="section-head">
        <p class="kicker">Our programs</p>
        <h2 id="programs-title">Where you fit in</h2>
      </div>
      <div class="program-cards">
        <figure class="program">
          <img src="assets/img/logo-kindred-project.svg" alt="The Kindred Project logo" width="400" height="400" loading="lazy" />
          <figcaption><strong>The Kindred Project</strong><span class="tag">College+</span></figcaption>
        </figure>
        <figure class="program program-kids">
          <img src="assets/img/logo-kindred-kids.svg" alt="The Kindred Kids logo" width="640" height="640" loading="lazy" />
          <figcaption><strong>The Kindred Kids</strong><span class="tag">High school</span></figcaption>
        </figure>
      </div>
    </section>

    <section class="support">
      <div class="wrap support-grid">
        <div>
          <p class="kicker">Support our work</p>
          <h2>Help us go further</h2>
          <p>Your contribution directly funds our programs, platform, and advocacy efforts &mdash; helping more students worldwide find their voice.</p>
          <a class="text-link" href="{GOFUNDME}" target="_blank" rel="noopener">Open our GoFundMe</a>
        </div>
        <div class="gfm-frame">
          <div class="gfm-embed" data-url="{GOFUNDME}/widget/medium"></div>
          <script defer src="https://www.gofundme.com/static/js/embed.js"></script>
        </div>
      </div>
    </section>
  </main>
"""

# ─── Get In Contact ────────────────────────────────────────────────────────────
REASONS = [
    ("Voices of Kindred Submission", "Contest Submissions",
     "Submitting a video for Voices of Kindred? Email us with the subject line <em>&ldquo;Voices of Kindred Submission&rdquo;</em> and include your video link, name, age, country, and a short written summary.",
     "Submit now"),
    ("Partnership Inquiry", "Partnerships &amp; Collaboration",
     "Are you an organization, school, or institution interested in working with us? We&rsquo;re always looking for partners who share our commitment to educational equity.",
     "Get in touch"),
    ("Press Inquiry", "Press &amp; Media",
     "Covering youth advocacy or education policy? We&rsquo;d love to share our story. Reach out with your publication name and what you&rsquo;re working on.",
     "Reach out"),
    (None, "General Questions",
     "Have something else on your mind? Don&rsquo;t hesitate to reach out. No question is too small &mdash; we genuinely love hearing from our community.",
     "Say hello"),
]


def envelope(subject, title, text, action):
    href = f"mailto:{EMAIL}" + (f"?subject={subject.replace(' ', '%20')}" if subject else "")
    subj = subject or "Hello!"
    return f"""          <li class="envelope">
            <p class="envelope-subject"><span>Subject:</span> {subj}</p>
            <h3>{title}</h3>
            <p>{text}</p>
            <a class="text-link" href="{href}">{action}</a>
          </li>"""


CONTACT = f"""
  <main id="main" class="contact-page">
    <section class="contact-hero wrap">
      <h1 class="visually-hidden">Get In Contact: help us help you</h1>
      <img class="wordmark-sm" src="assets/img/btn-contact.svg" alt="" width="396" height="150" />
      <div class="postcard">
        <div class="postcard-photo">
          <img src="assets/img/contact-portrait.svg" alt="A member of The Kindred Project smiling at an event" width="1100" height="1008" />
          <span class="tape tape-tl" aria-hidden="true"></span>
          <span class="tape tape-br" aria-hidden="true"></span>
          <p class="postcard-greeting" aria-hidden="true">Greetings from<br /><b>Washington, DC</b></p>
        </div>
        <div class="postcard-back">
          <div class="stamp-zone" aria-hidden="true">
            <div class="stamp">
              <div class="stamp-face">
                {CAPITOL}
                <span class="stamp-text">Washington, D.C.</span>
              </div>
            </div>
            <svg class="postmark" viewBox="0 0 220 120">
              <defs><path id="pm-ring" d="M60 60 m-44 0 a44 44 0 1 1 88 0 a44 44 0 1 1 -88 0" /></defs>
              <circle cx="60" cy="60" r="54" />
              <circle cx="60" cy="60" r="34" />
              <text><textPath href="#pm-ring" startOffset="2%">WASHINGTON &middot; D.C. &middot; THE KINDRED PROJECT &middot;</textPath></text>
              <text class="pm-center" x="60" y="57">EST.</text>
              <text class="pm-center" x="60" y="72">2025</text>
              <path class="pm-wave" d="M118 36 q12 -8 24 0 t24 0 t24 0 t24 0 M118 52 q12 -8 24 0 t24 0 t24 0 t24 0 M118 68 q12 -8 24 0 t24 0 t24 0 t24 0 M118 84 q12 -8 24 0 t24 0 t24 0 t24 0" />
            </svg>
          </div>
          <p class="postcard-big" aria-hidden="true">Help us<br /><em>help you.</em></p>
          <p class="postcard-note">Come work with us to make education more accessible for all. We&rsquo;d love to hear from you.</p>
          <div class="address">
            <p>The Kindred Project</p>
            <p>Washington, DC</p>
            <p><a href="mailto:{EMAIL}">{EMAIL}</a></p>
          </div>
        </div>
      </div>
    </section>

    <section class="mailroom wrap" aria-labelledby="mail-title">
      <div class="mail-head">
        <p class="kicker">Get in touch</p>
        <h2 id="mail-title">We&rsquo;re just an email away</h2>
        <p>Whether you&rsquo;re a student with a question about Voices of Kindred, an educator interested in partnering, a journalist, or simply someone who believes in our mission &mdash; reach out and we&rsquo;ll get back to you within a few days.</p>
        <a class="email-big" href="mailto:{EMAIL}">{EMAIL}</a>
      </div>
      <ul class="envelopes">
{chr(10).join(envelope(*r) for r in REASONS)}
      </ul>
    </section>

    <section class="dc" aria-labelledby="dc-title">
      <div class="wrap dc-grid">
        <div class="dc-map">
          <svg viewBox="0 0 240 240" role="img" aria-labelledby="dc-map-title">
            <title id="dc-map-title">A hand-drawn outline of Washington, DC, with the Potomac River along its southwest edge</title>
            <path class="dc-ghost" d="M120 216 L22 118 L40 100" />
            <path class="dc-line" d="M120 20 L218 118 L132 204 C118 192, 112 176, 96 166 C80 156, 74 140, 62 128 C54 120, 46 110, 40 100 Z" />
            <path class="dc-river" d="M28 92 C40 104, 50 114, 58 124 C70 138, 76 154, 92 164 C108 174, 116 190, 128 206 L138 222" />
            <path class="dc-star" d="M126 104 l4.5 10 10.8 1 -8.2 7.1 2.5 10.6 -9.6 -5.6 -9.6 5.6 2.5 -10.6 -8.2 -7.1 10.8 -1 Z" />
          </svg>
          <p class="scrawl map-note map-note-us">somewhere in here!</p>
          <p class="scrawl map-note map-note-river">Potomac</p>
        </div>
        <div class="dc-text">
          <p class="kicker">Home base</p>
          <h2 id="dc-title">Based in <span class="boxed">Washington, DC</span></h2>
          <p>Operating and connecting students <strong>globally</strong>.</p>
          <p class="coords">38.9072&deg; N &nbsp;/&nbsp; 77.0369&deg; W</p>
        </div>
      </div>
      <div class="skyline" aria-hidden="true">
        {MONUMENT}
        {CAPITOL}
      </div>
    </section>
  </main>
"""

# ─── Voices of Kindred ─────────────────────────────────────────────────────────
VOICES = f"""
  <main id="main">
    <section class="page-head wrap">
      <h1 class="wordmark"><img src="assets/img/btn-voices.svg" alt="Voices of Kindred" width="395" height="150" /></h1>
      <div class="page-head-text">
        <p class="scrawl">coming soon</p>
        <p>Something exciting is on its way. Stay tuned.</p>
      </div>
    </section>

    <section class="soon wrap">
      <div class="soon-card">
        <p class="kicker">Coming soon</p>
        <h2>We&rsquo;re working on something big.</h2>
        <p>Voices of Kindred &mdash; our global video submission contest amplifying student perspectives on education policy &mdash; is launching soon. Check back here for updates, or get in touch if you&rsquo;d like to be notified when we go live.</p>
        <a class="btn" href="getincontact.html">Get notified</a>
      </div>
      <figure class="polaroid soon-photo" aria-hidden="true"><img src="assets/img/snap-classroom.svg" alt="" width="570" height="760" loading="lazy" /></figure>
    </section>
  </main>
"""


if __name__ == "__main__":
    page("index.html", "The Kindred Project",
         "Giving youth worldwide the tools they need to succeed. The Kindred Project and The Kindred Kids, based in Washington, DC.", HOME)
    page("ourmission.html", "Our Mission | The Kindred Project",
         "The Kindred Project's mission is to make education truly for all.", MISSION)
    page("getincontact.html", "Get In Contact | The Kindred Project",
         "Help us help you. Reach The Kindred Project in Washington, DC.", CONTACT)
    page("voicesofkindred.html", "Voices of Kindred | The Kindred Project",
         "Voices of Kindred, our global video submission contest, is launching soon.", VOICES)
    print("built 4 pages")
