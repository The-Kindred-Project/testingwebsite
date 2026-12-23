#!/usr/bin/env python3
"""Builds the static pages of the Kindred Project test site from one shared header and footer.
Run: python3 build.py  (writes the .html files next to it)."""
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent

# Raster images live in the original site repository, pinned to the commit they were read from,
# because this repository was published through a text-only push.
IMG = "https://raw.githubusercontent.com/The-Kindred-Project/thekindredproject/c06b0cc91067442ae0d3314c723deaa4febcd5ff/Images"
EMAIL = "thekindredproject.outreach@gmail.com"

NAV = [
    ("voicesofkindred.html", "Voices of Kindred"),
    ("ourmission.html", "Our Mission"),
]

CUR = ' aria-current="page"'
ARROW = '<span class="arrow" aria-hidden="true">→</span>'


def head(title, description):
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1" />
  <title>{title}</title>
  <meta name="description" content="{description}" />
  <meta name="theme-color" content="#fdfaf1" media="(prefers-color-scheme: light)" />
  <meta name="theme-color" content="#12152a" media="(prefers-color-scheme: dark)" />
  <meta property="og:title" content="{title}" />
  <meta property="og:description" content="{description}" />
  <meta property="og:image" content="{IMG}/README/Banner/TheKindredProjectBanner.jpg" />
  <link rel="icon" href="favicon.svg" type="image/svg+xml" />
  <link rel="icon" href="{IMG}/Logos/TheKindredProjectFavicon.png" type="image/png" />
  <link rel="preconnect" href="https://fonts.googleapis.com" />
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
  <link href="https://fonts.googleapis.com/css2?family=DM+Sans:opsz,wght@9..40,400;9..40,500;9..40,700&family=Playfair+Display:ital,wght@0,700;1,400&display=swap" rel="stylesheet" />
  <link rel="stylesheet" href="assets/css/site.css" />
</head>
<body>
  <a class="skip-link" href="#main">Skip to content</a>
"""


def masthead(current):
    links = "\n".join(
        f'        <a href="{href}"{CUR if href == current else ""}>{label}</a>'
        for href, label in NAV
    )
    cta_current = ' aria-current="page"' if current == "getincontact.html" else ""
    return f"""
  <header class="masthead" data-masthead>
    <div class="masthead-bar" data-bar>
      <a class="brand" href="index.html" aria-label="The Kindred Project home">
        <img class="brand-mark" src="assets/img/kindred-mark.svg" alt="" width="40" height="40" />
        <span class="brand-name">The Kindred Project<small>Education truly for all</small></span>
      </a>
      <button type="button" class="menu-toggle" data-menu-toggle aria-expanded="false" aria-controls="site-nav" aria-label="Open menu">
        <svg viewBox="0 0 20 20" aria-hidden="true">
          <path class="bars" d="M3 6.5 H17 M3 13.5 H17"></path>
          <path class="cross" d="M4.5 4.5 L15.5 15.5 M15.5 4.5 L4.5 15.5"></path>
        </svg>
      </button>
      <nav id="site-nav" class="nav" data-nav aria-label="Main">
{links}
        <a class="nav-cta" href="getincontact.html"{cta_current}>Get in Contact</a>
      </nav>
    </div>
  </header>
"""


FOOTER = f"""
  <footer class="site-footer">
    <div class="wrap">
      <div class="footer-grid">
        <div class="footer-brand">
          <img src="{IMG}/Logos/TheKindredProjectLogo.png" alt="The Kindred Project" width="96" height="96" loading="lazy" />
          <p class="footer-tagline">Making education truly for all.</p>
        </div>
        <div class="footer-col">
          <h4>Explore</h4>
          <ul>
            <li><a href="index.html">Home</a></li>
            <li><a href="voicesofkindred.html">Voices of Kindred</a></li>
            <li><a href="ourmission.html">Our Mission</a></li>
            <li><a href="getincontact.html">Get in Contact</a></li>
          </ul>
        </div>
        <div class="footer-col">
          <h4>Reach us</h4>
          <ul>
            <li><a href="mailto:{EMAIL}">{EMAIL}</a></li>
            <li>Based in Virginia, USA</li>
            <li><a href="https://www.gofundme.com/f/empowering-immigrant-youth-through-education" rel="noopener">Support on GoFundMe</a></li>
          </ul>
        </div>
      </div>
      <p class="footer-base">© <span data-year>2026</span> The Kindred Project</p>
    </div>
  </footer>
"""


def page(filename, title, description, body, scripts=()):
    tail = "".join(f'\n  <script src="{s}" defer></script>' for s in ("assets/js/site.js", *scripts))
    html = head(title, description) + masthead(filename) + '\n  <main id="main">\n' + body + "\n  </main>\n" + FOOTER + tail + "\n</body>\n</html>\n"
    (OUT / filename).write_text(html, encoding="utf-8")


# ─── Home ────────────────────────────────────────────────────
page(
    "index.html",
    "Home | The Kindred Project",
    "Giving youth worldwide the tools they need to succeed.",
    f"""
    <section class="hero">
      <div class="wrap hero-grid">
        <div class="reveal">
          <div class="eyebrow">Welcome</div>
          <h1>Giving youth worldwide the tools they need to <em>succeed.</em></h1>
          <p class="lede">The Kindred Project works at the intersection of policy, advocacy, and youth empowerment — because every young person deserves access to quality education, regardless of where they were born.</p>
          <div class="btn-row">
            <a href="ourmission.html" class="btn btn-primary">Learn About Our Mission {ARROW}</a>
            <a href="getincontact.html" class="btn btn-ghost">Get In Contact</a>
          </div>
        </div>
        <div class="hero-art reveal" style="--d: 120ms">
          <img src="{IMG}/Visuals/Props.png" alt="" width="1537" height="1377" fetchpriority="high" />
        </div>
      </div>
    </section>

    <section class="wrap" aria-label="At a glance">
      <div class="stats reveal">
        <div class="stat"><span class="stat-number">4+</span><span class="stat-label">Countries Reached</span></div>
        <div class="stat"><span class="stat-number">2</span><span class="stat-label">Active Programs</span></div>
        <div class="stat"><span class="stat-number">2025</span><span class="stat-label">Founded</span></div>
      </div>
    </section>

    <section class="section">
      <div class="wrap purpose">
        <div class="reveal">
          <div class="eyebrow">Our Purpose</div>
          <h2>Education is a right, <em>not a privilege.</em></h2>
        </div>
        <div class="reveal" style="--d: 100ms">
          <p class="lede">By advancing education policy, creating accessibility worldwide, and highlighting youth voices, The Kindred Project is making student dreams turn into a reality — both now, and for the generations to come.</p>
          <a href="ourmission.html" class="btn btn-ghost">Read our mission {ARROW}</a>
        </div>
      </div>
    </section>

    <section class="section" style="padding-top: 0">
      <div class="wrap">
        <div class="section-head reveal">
          <div class="eyebrow">What We Do</div>
          <h2>Three pillars of change</h2>
        </div>
        <div class="pillars">
          <a href="voicesofkindred.html" class="pillar reveal">
            <span class="pillar-num">01</span>
            <h3>Amplify Youth Voices</h3>
            <p>We give students a global stage to share ideas on education policy, equity, and innovation through our Voices of Kindred contest.</p>
            <span class="pillar-link">Voices of Kindred {ARROW}</span>
          </a>
          <a href="ourmission.html" class="pillar reveal" style="--d: 90ms">
            <span class="pillar-num">02</span>
            <h3>Advance Education Policy</h3>
            <p>We advocate for systemic changes that improve access, reduce barriers, and prioritize historically underserved learners.</p>
            <span class="pillar-link">Our mission {ARROW}</span>
          </a>
          <a href="getincontact.html" class="pillar reveal" style="--d: 180ms">
            <span class="pillar-num">03</span>
            <h3>Build Global Community</h3>
            <p>We connect students, educators, and changemakers across borders — because diverse perspectives create the most powerful solutions.</p>
            <span class="pillar-link">Get in contact {ARROW}</span>
          </a>
        </div>
      </div>
    </section>

    <section class="section" id="events" style="padding-top: 0">
      <div class="wrap">
        <div class="section-head reveal">
          <div class="eyebrow">Events</div>
          <h2>What's happening</h2>
          <p class="lede">Stay up to date with contests, webinars, meetups, and more.</p>
        </div>
        <div id="calendar-events" class="calendar reveal"></div>
      </div>
    </section>

    <section class="cta section" data-theme="dark">
      <div class="wrap reveal">
        <h2>Ready to make a <em>difference?</em></h2>
        <p class="lede">Join our community of young advocates and help shape the future of education.</p>
        <div class="btn-row">
          <a href="voicesofkindred.html" class="btn btn-primary">Submit Your Voice {ARROW}</a>
          <a href="getincontact.html" class="btn btn-ghost">Get In Contact</a>
        </div>
      </div>
    </section>
""",
    scripts=("assets/js/events.js",),
)

# ─── Our Mission ─────────────────────────────────────────────
TEAM = [
    ("Zahra", "Zahra Isgandarova", "Founder and CEO",
     "As the founder and CEO of The Kindred Project, Zahra Isgandarova is committed to ensuring that no matter the background, education and opportunity can be truly for all. From directing officers to leading initiatives for community advocacy, she is here to ensure that every individual has the chance to succeed."),
    ("Alina", "Alina Davis", "Director of Events and Logistics",
     "Alina is the Head of Logistics at the Kindred Project, primarily dealing with the planning and analytical side of the organization. She is excited to continue working alongside her peers to aid immigrant and foreign youth."),
    ("Anshika", "Anshika Musigumpala", "Head Director of Finance",
     "Here at Kindred Project, I am the Director of Finance. I help with fundraisers as well as budget management."),
    ("Sunny", "Sunny Vuyyuri", "Under Director of Finance",
     "Sunny works in Finance and Outreach for The Kindred Project. Sunny ensures that The Kindred Project can continue alongside the rest of the team in order to create a safer environment for all."),
    ("Jessita", "Jessita Mallina", "Director of Social Media and PR",
     "Jessita Mallina is the Social Media Manager of the Kindred Project. In the past, Jessi has done several changemaker campaigns such as the Kindred Project. Jessi hopes to show, through her role as social media director, the impact social media has on a movement. In the future, Jessi is planning on pursuing international law and to continue fighting for justice."),
    ("Daniel", "Daniel Bocheko", "Under Director of Events and Logistics",
     "Daniel Bocheko has a wide range of experience, living for periods of time overseas. Over 3 continents, he has been exposed to diverse experiences of youth across the world. Currently he enjoys participating in theater productions and is working towards a career potentially in law or psychology."),
]
team_html = "\n".join(
    f"""          <article class="member reveal" style="--d: {(i % 3) * 90}ms">
            <div class="member-photo"><img src="{IMG}/Team/{key}.jpg" alt="{name}" loading="lazy" /></div>
            <div class="member-info">
              <h3 class="member-name">{name}</h3>
              <span class="member-role">{role}</span>
              <p class="member-bio">{bio}</p>
            </div>
          </article>"""
    for i, (key, name, role, bio) in enumerate(TEAM)
)

VALUES = [
    ("Equity", "We believe geography, background, and circumstance should never determine the quality of education a young person receives."),
    ("Amplification", "The people most affected by education systems are students themselves. We center their voices in every conversation about change."),
    ("Action", "We don't just talk about change — we advocate for it, partner with institutions, and push for policies that make a real difference."),
    ("Community", "Change is collective. We bring together students, educators, and advocates from around the world to build something bigger than any one of us."),
]
values_html = "\n".join(
    f"""          <div class="value reveal" style="--d: {(i % 2) * 90}ms">
            <h3>{t}</h3>
            <p>{d}</p>
          </div>"""
    for i, (t, d) in enumerate(VALUES)
)

page(
    "ourmission.html",
    "Our Mission | The Kindred Project",
    "Learn more about the Kindred Project's mission to make education truly for all.",
    f"""
    <section class="page-head">
      <div class="wrap reveal">
        <div class="eyebrow">Our Mission</div>
        <h1>Who we <em>are</em></h1>
        <p class="lede">Learn more about the Kindred Project's mission to make education truly for all.</p>
      </div>
    </section>

    <section class="section">
      <div class="wrap reveal">
        <blockquote class="mission-quote">Here at The Kindred Project, we have a mission to make education truly for all. By advancing education policy, creating accessibility worldwide, and highlighting youth voices, The Kindred Project is making student dreams turn into a reality — both now, and for the generations to come.</blockquote>
      </div>
    </section>

    <section class="section" style="padding-top: 0">
      <div class="wrap">
        <div class="section-head reveal">
          <div class="eyebrow">What We Believe</div>
          <h2>Our core values</h2>
        </div>
        <div class="values">
{values_html}
        </div>
      </div>
    </section>

    <section class="section" id="team" style="padding-top: 0">
      <div class="wrap">
        <div class="section-head reveal">
          <div class="eyebrow">The People Behind It</div>
          <h2>Meet the team</h2>
        </div>
        <div class="team">
{team_html}
        </div>
      </div>
    </section>

    <section class="wrap" id="support">
      <div class="support reveal">
        <div>
          <div class="eyebrow">Support Our Work</div>
          <h2>Help us go further</h2>
          <p>Your contribution directly funds our programs, platform, and advocacy efforts — helping more students worldwide find their voice.</p>
          <a class="btn btn-primary" href="https://www.gofundme.com/f/empowering-immigrant-youth-through-education" rel="noopener">Donate on GoFundMe {ARROW}</a>
        </div>
        <div class="gfm-embed" data-url="https://www.gofundme.com/f/empowering-immigrant-youth-through-education/widget/medium"></div>
      </div>
      <script defer src="https://www.gofundme.com/static/js/embed.js"></script>
    </section>
""",
)

# ─── Contact ─────────────────────────────────────────────────
REASONS = [
    ("Contest Submissions",
     'Submitting a video for Voices of Kindred? Email us with the subject line <em>"Voices of Kindred Submission"</em> and include your video link, name, age, country, and a short written summary.',
     "?subject=Voices%20of%20Kindred%20Submission", "Submit now"),
    ("Partnerships &amp; Collaboration",
     "Are you an organization, school, or institution interested in working with us? We're always looking for partners who share our commitment to educational equity.",
     "?subject=Partnership%20Inquiry", "Get in touch"),
    ("Press &amp; Media",
     "Covering youth advocacy or education policy? We'd love to share our story. Reach out with your publication name and what you're working on.",
     "?subject=Press%20Inquiry", "Reach out"),
    ("General Questions",
     "Have something else on your mind? Don't hesitate to reach out. No question is too small — we genuinely love hearing from our community.",
     "", "Say hello"),
]
reasons_html = "\n".join(
    f"""          <div class="reason reveal" style="--d: {(i % 2) * 90}ms">
            <h3>{t}</h3>
            <p>{d}</p>
            <a href="mailto:{EMAIL}{q}" class="reason-link">{label} {ARROW}</a>
          </div>"""
    for i, (t, d, q, label) in enumerate(REASONS)
)

page(
    "getincontact.html",
    "Contact | The Kindred Project",
    "Come work with us to make education more accessible for all. We'd love to hear from you.",
    f"""
    <section class="page-head">
      <div class="wrap reveal">
        <div class="eyebrow">Get In Touch</div>
        <h1>Contact <em>us</em></h1>
        <p class="lede">Come work with us to make education more accessible for all. We'd love to hear from you.</p>
      </div>
    </section>

    <section class="section">
      <div class="wrap">
        <div class="section-head reveal">
          <h2>We're just an email away</h2>
          <p class="lede">Whether you're a student with a question about Voices of Kindred, an educator interested in partnering, a journalist, or simply someone who believes in our mission — reach out and we'll get back to you within a few days.</p>
          <div><a href="mailto:{EMAIL}" class="email-hero">{EMAIL}</a></div>
        </div>
        <div class="reasons">
{reasons_html}
        </div>
      </div>
    </section>

    <section class="wrap">
      <div class="place-note reveal">
        <p>Based in <strong>Virginia, USA</strong> — operating and connecting students <strong>globally</strong>.</p>
      </div>
    </section>
""",
)

# ─── Voices of Kindred ───────────────────────────────────────
page(
    "voicesofkindred.html",
    "Voices Of Kindred | The Kindred Project",
    "Voices of Kindred, our global video submission contest amplifying student perspectives on education policy, is launching soon.",
    f"""
    <section class="page-head">
      <div class="wrap reveal">
        <div class="eyebrow">Voices of Kindred</div>
        <h1>Voices of <em>Kindred</em></h1>
        <p class="lede">Something exciting is on its way. Stay tuned.</p>
      </div>
    </section>

    <section class="section">
      <div class="wrap coming reveal">
        <span class="badge">Coming Soon</span>
        <h2 style="font-size: clamp(32px, 4.4vw, 52px)">We're working on something big.</h2>
        <p class="lede">Voices of Kindred — our global video submission contest amplifying student perspectives on education policy — is launching soon. Check back here for updates, or get in touch if you'd like to be notified when we go live.</p>
        <div class="btn-row">
          <a href="getincontact.html" class="btn btn-primary">Get Notified {ARROW}</a>
        </div>
      </div>
    </section>
""",
)

print("built", sorted(p.name for p in OUT.glob("*.html")))
